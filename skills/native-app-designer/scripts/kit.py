#!/usr/bin/env python3
"""Put the HTML kit and the document templates into a product's project. Standard library only; never asks anything.

  kit.py docs DESIGN_DIR [NAME ...]  copy the named document templates that are not there yet: README.md, PRODUCT.md and
                                     REQUIREMENTS.md (the default), PALETTE.md, REVIEW.md, or "all". Each at its stage
  kit.py install DESIGN_DIR          copy the kit into DESIGN_DIR/kit and write kit/data.js (Apple's type table and
                                     system colours as data); safe to run again: it replaces the kit, nothing else
  kit.py design DESIGN_DIR [--platforms ios,macos] [--name NAME] [--languages es,en]
                                     write DESIGN_DIR/design.html, the one page that holds the design, from the template,
                                     if it does not exist: a sample component and a sample screen for each platform in
                                     play (the ones given, else the ones REQUIREMENTS.md marks in the first version)
  kit.py options DESIGN_DIR [--platforms ios] [--name NAME] [--languages es]
                                     write DESIGN_DIR/options.html and options.css, the page the person chooses from: three
                                     designs by three palettes on the two or three main screens of the first platform
  kit.py structure DESIGN_DIR [--name NAME] [--languages es]
                                     write DESIGN_DIR/structure.html: where each platform puts things, in grey blocks, to
                                     answer a question about structure. Only its #structure block is edited
  kit.py palette DESIGN_DIR          from DESIGN_DIR/PALETTE.md: write kit/tokens.css and replace the generated tables of
                                     design.html's Palette view (every colour in every appearance, each contrast pair as
                                     tokens.py measures it, type, shape, spacing, motion). Run it after PALETTE.md changes
  kit.py version                     print the kit's version

DESIGN_DIR is the product's folder in the person's project, normally <project>/docs/design (or another folder the user
names). Everything inside DESIGN_DIR is written safely; when DESIGN_DIR is <project>/docs/design, `kit.py docs` also
creates <project>/DESIGN.md at the project root if it does not exist yet so coding agents find the design immediately.
SCREENS.md, COMPONENTS.md and design.spec.json are generated from design.html by check_design.py --write-notes.
"""
import html
import json
import os
import re
import sys

sys.dont_write_bytecode = True
SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.join(SKILL, 'assets', 'kit')
DATA = os.path.join(SKILL, 'assets', 'data')
TEMPLATES = os.path.join(SKILL, 'assets', 'templates')


def write_inside(root, path, data):
    """Write text or bytes to path. A symbolic link, or a path that resolves outside root, is refused: a project that
    is not the person's own could otherwise aim a write at any file they can change."""
    real_root, real_path = os.path.realpath(root), os.path.realpath(path)
    if os.path.islink(path) or not (real_path + os.sep).startswith(real_root + os.sep):
        raise ValueError('%s is a symbolic link or leaves %s: not written' % (path, root))
    os.makedirs(os.path.dirname(real_path), exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, 'O_NOFOLLOW', 0), 0o644)
    with os.fdopen(fd, 'wb') as f:
        f.write(data if isinstance(data, bytes) else data.encode('utf-8'))


def named(argv):
    """--name on one line, and the language codes of --languages, the base one first."""
    name = re.sub(r'[\r\n\t]+', ' ', argv[argv.index('--name') + 1]).strip() if '--name' in argv[:-1] else ''
    codes = argv[argv.index('--languages') + 1].split(',') if '--languages' in argv[:-1] else []
    return name, [c for c in codes if re.match(r'^[a-z]{2,3}(-[A-Za-z0-9]{2,8})?$', c)]


def script_json(value):
    """A JSON string that is safe inside an HTML <script> block: a name can hold </script>."""
    return json.dumps(str(value), ensure_ascii=False).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')


def version():
    m = re.search(r"KIT = '([^']+)'", open(os.path.join(KIT, 'pd.js'), encoding='utf-8').read())
    return m.group(1) if m else 'unknown'


def install(design):
    target = os.path.join(design, 'kit')
    os.makedirs(target, exist_ok=True)
    copied = []
    for name in sorted(os.listdir(KIT)):
        if name.endswith(('.css', '.js')):
            write_inside(design, os.path.join(target, name), open(os.path.join(KIT, name), 'rb').read())
            copied.append(name)
    data = {'kit': version()}
    for key, name in (('appleType', 'apple-type.json'), ('appleColors', 'apple-colors.json'), ('applePalette', 'apple-palette.json')):
        path = os.path.join(DATA, name)
        if os.path.exists(path):
            data[key] = json.load(open(path, encoding='utf-8'))
    write_inside(design, os.path.join(target, 'data.js'), '/* Generated by native-app-designer kit.py from the skill\'s data files. Do not edit. */\n'
                 'window.PD_DATA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print('kit %s installed in %s: %s, data.js' % (version(), target, ', '.join(copied)))
    return 0


def docs(design, names=()):
    os.makedirs(design, exist_ok=True)
    root = design
    plan = [(n, design) for n in ('README.md', 'PRODUCT.md', 'REQUIREMENTS.md', 'PALETTE.md', 'REVIEW.md')]
    wanted = set(names) if names else {'README.md', 'PRODUCT.md', 'REQUIREMENTS.md'}
    unknown = sorted(wanted - {p[0] for p in plan} - {'all'})
    if unknown:
        print('error: unknown document(s): %s. Known: %s, all' % (', '.join(unknown), ', '.join(p[0] for p in plan)))
        return 2
    created = False
    for name, folder in [p for p in plan if p[0] in wanted or 'all' in wanted]:
        source, dest = os.path.join(TEMPLATES, name), os.path.join(folder, name)
        if os.path.lexists(dest):
            print('kept    %s (it exists)' % dest)
        elif os.path.exists(source):
            write_inside(root, dest, open(source, 'rb').read())
            print('created %s' % dest)
            created = True
    if created:
        print('Fill each one now with what the request and the code already say; mark open only what is unsettled. A file left '
              'with the template\'s [bracketed] placeholders is a defect, and check_design.py reports it.')
    norm = os.path.normpath(os.path.abspath(design))
    parent = os.path.dirname(norm)
    if os.path.basename(norm) == 'design' and os.path.basename(parent) == 'docs':
        project_root = os.path.dirname(parent)
        root_doc = os.path.join(project_root, 'DESIGN.md')
        root_tpl = os.path.join(TEMPLATES, 'DESIGN.md')
        if not os.path.lexists(root_doc) and os.path.exists(root_tpl):
            write_inside(project_root, root_doc, open(root_tpl, 'rb').read())
            print('created %s (project-root agent entry point -> docs/design/)' % root_doc)
        elif os.path.lexists(root_doc):
            print('kept    %s (it exists)' % root_doc)
    return 0


PLATFORMS = ('ios', 'ipados', 'macos', 'tvos', 'watchos', 'android')


def platforms_for(design, argv):
    """The platforms in play: the ones given, else the ones REQUIREMENTS.md names, else iPhone and Android."""
    if '--platforms' in argv[:-1]:
        return [p for p in argv[argv.index('--platforms') + 1].split(',') if p in PLATFORMS]
    try:
        text = open(os.path.join(design, 'REQUIREMENTS.md'), encoding='utf-8').read()
        rows = [[c.strip() for c in line.strip().strip('|').split('|')] for line in text.splitlines() if line.strip().startswith('|')]
        header = next(r for r in rows if 'iPhone' in r and 'Android' in r)
        first = next(r for r in rows if r and r[0].strip('* ') == 'In the first version')
        names = {'iPhone': 'ios', 'iPad': 'ipados', 'Mac': 'macos', 'Apple TV': 'tvos', 'Apple Watch': 'watchos', 'Android': 'android'}
        found = [names[c] for i, c in enumerate(header) if c in names and i < len(first) and first[i] and not re.match(r'(no\b|—|-+$|\[)', first[i].lower())]
        return found or ['ios', 'android']
    except (OSError, StopIteration):
        return ['ios', 'android']


def configure(text, platforms):
    """Keep the templates, the menu bar and the menu strings of the platforms in play; drop the rest."""
    def keep(m):
        wanted = [p for p in m.group(1).split() if p in platforms]
        return m.group(0).replace('data-platform="%s"' % m.group(1), 'data-platform="%s"' % ' '.join(wanted), 1) if wanted else ''
    text = re.sub(r'<template data-(?:screen|component)="[^"]*" data-platform="([^"]*)"[^>]*>.*?</template>\n*', keep, text, flags=re.S)
    text = re.sub(r'"platforms": \[[^\]]*\]', '"platforms": ' + json.dumps(platforms), text, count=1)
    if 'macos' not in platforms:
        text = re.sub(r'^  "menuBar": \[\n.*?^  \],\n', '', text, flags=re.M | re.S)
        text = re.sub(r'^\s*"(?:sys\.)?menu\.[^\n]*\n', '', text, flags=re.M)
    return text


def system(design, argv):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import tokens as T
    source = os.path.join(design, 'PALETTE.md')
    try:
        tk, _, _ = T.load(source)
    except (ValueError, OSError) as e:
        print('error: %s: the system stage writes PALETTE.md first (%s)' % (source, e))
        return 2
    os.makedirs(design, exist_ok=True)
    if not os.path.exists(os.path.join(design, 'kit', 'pd.js')):
        install(design)
    write_inside(design, os.path.join(design, 'kit', 'tokens.css'), T.css(tk))
    dest, e = os.path.join(design, 'design.html'), html.escape
    if os.path.islink(dest):
        print('error: %s is a symbolic link: not read and not written' % dest)
        return 2
    new = not os.path.exists(dest)
    text = open(os.path.join(TEMPLATES, 'design.html') if new else dest, encoding='utf-8').read()
    if new:
        text = configure(text, platforms_for(design, argv)).replace('"product": "Product name"', '"product": %s' % script_json(tk.get('name', 'Product')))
    out = ['<section class="pd-sys">']
    for mode in T.modes_present(tk):
        base, hc = (mode[:-3], True) if mode.endswith('-hc') else (mode, False)
        out.append('<h2>Palette · %s</h2>\n<div class="pd-swatches" data-appearance="%s"%s>' % (e(mode), e(base), ' data-contrast="increased"' if hc else ''))
        for name, value in T.mode_colors(tk, mode).items():
            out.append('<figure class="pd-sw"><i style="background: var(--color-%s);"></i><figcaption><b>%s</b><br>%s</figcaption></figure>' % (T.kebab(name), e(name), e(str(value))))
        out.append('</div>')
    for platform in T.PLATFORM_SECTIONS:
        for mode in T.modes_present(tk):
            own = T.platform_colors(tk, platform, mode)
            if not own:
                continue
            base, hc = (mode[:-3], True) if mode.endswith('-hc') else (mode, False)
            out.append('<h2>Palette · %s only · %s</h2>\n<div class="pd-swatches" data-platform="%s" data-appearance="%s"%s>' % (
                e(platform), e(mode), e(platform), e(base), ' data-contrast="increased"' if hc else ''))
            out += ['<figure class="pd-sw"><i style="background: var(--color-%s);"></i><figcaption><b>%s</b><br>%s</figcaption></figure>' % (T.kebab(n), e(n), e(str(v))) for n, v in own.items()]
            out.append('</div>')
    pairs, rows = T.measure(tk)
    out.append('<h2>Contrast, measured by tokens.py (%d pairs)</h2>\n<table><tr><th>Component</th><th>Appearance</th><th>Text on background, as drawn</th><th>Ratio</th><th>Needs</th><th></th></tr>' % len(pairs))
    for name, mode, r, need, f, b in rows:
        if r is None:
            out.append('<tr><td>%s</td><td>%s</td><td colspan="3">its colours cannot be read</td><td class="pd-fail">FAIL</td></tr>' % (e(name), e(mode)))
        else:
            out.append('<tr><td>%s</td><td>%s</td><td>%s on %s</td><td>%.2f : 1</td><td>%.1f</td><td%s>%s</td></tr>' % (
                e(name), e(mode), T.to_hex(f), T.to_hex(b), r, need, '' if r >= need else ' class="pd-fail"', 'ok' if r >= need else 'FAIL'))
    out.append('</table>')
    if not pairs:
        out.append('<p>No component in PALETTE.md has both textColor and backgroundColor, so no contrast was measured.</p>')
    for title, group in (('Roles mapped onto the palette', 'roles'), ('Type', 'typography'), ('Shape', 'rounded'), ('Spacing', 'spacing'), ('Motion', 'motion')):
        flat = T.flat(((tk.get('colors') or {}).get('roles') if group == 'roles' else tk.get(group)) or {})
        if flat:
            out.append('<h2>%s</h2>\n<table><tr><th>Token</th><th>Value</th></tr>' % title)
            out += ['<tr><td>%s</td><td>%s</td></tr>' % (e(k), e(str(v))) for k, v in flat.items()]
            out.append('</table>')
    folder = os.path.join(design, 'icon')
    icons = sorted(n for n in os.listdir(folder) if n.lower().endswith('.svg')) if os.path.isdir(folder) else []
    if 'app-icon.svg' in icons:
        icons = [n for n in ('app-icon.svg', 'app-icon-dark.svg') if n in icons]
    if icons:
        out.append('<h2>App icon</h2>\n<p>' + ' '.join('<img src="icon/%s" alt="%s" width="160" height="160" style="border-radius: 36px">' % (e(n), e(n[:-4])) for n in icons) + '</p>')
    out.append('<p>Generated from PALETTE.md. Text sizes follow the Text size control in the gallery above; nothing here is a measure to copy.</p>\n</section>')
    block = '<!-- pd:generated -->\n' + '\n'.join(out) + '\n<!-- /pd:generated -->'
    if '<!-- pd:generated -->' not in text:
        print('error: %s has no <!-- pd:generated --> block to replace' % dest)
        return 2
    text = re.sub(r'<!-- pd:generated -->.*?<!-- /pd:generated -->', lambda m: block, text, count=1, flags=re.S)
    write_inside(design, dest, text)
    print('%s %s: %d colours in %d appearances, %d contrast pairs' % ('created' if new else 'updated the tables of', dest, len(T.mode_colors(tk, T.modes_present(tk)[0])), len(T.modes_present(tk)), len(pairs)))
    return 0


def design_page(design, argv=()):
    """The one page that holds the design."""
    dest = os.path.join(design, 'design.html')
    if os.path.lexists(dest):
        print('kept %s (it exists)' % dest)
        return 0
    os.makedirs(design, exist_ok=True)
    if not os.path.exists(os.path.join(design, 'kit', 'pd.js')):
        install(design)
    platforms = platforms_for(design, list(argv))
    text = configure(open(os.path.join(TEMPLATES, 'design.html'), encoding='utf-8').read(), platforms)
    argv = list(argv)
    name, codes = named(argv)
    if name:
        clean_name = re.sub(r'[\r\n\t]+', ' ', name).strip()
        if clean_name:
            text = text.replace('"product": "Product name"', '"product": %s' % script_json(clean_name), 1).replace('<title>Product · Design</title>', '<title>%s · Design</title>' % html.escape(clean_name), 1)
    if codes:
        text = re.sub(r'"languages": \[[^\]]*\]', '"languages": [%s]' % ', '.join('"%s"' % c for c in codes), text, count=1)
        text = text.replace('<html lang="en">', '<html lang="%s">' % codes[0], 1)
    write_inside(design, dest, text)
    print('created %s for %s. Each screen goes in its configuration first (flow, presentation, touch, notes), then its template.' % (dest, ', '.join(platforms)))
    return 0


def options_page(design, argv=()):
    """The page to choose from: three designs by three palettes on the two or three main screens."""
    dest = os.path.join(design, 'options.html')
    if os.path.lexists(dest):
        print('kept %s (it exists)' % dest)
        return 0
    os.makedirs(design, exist_ok=True)
    install(design)
    argv = list(argv)
    main_platform = (platforms_for(design, argv) or ['ios'])[0]
    text = open(os.path.join(TEMPLATES, 'options.html'), encoding='utf-8').read()
    text = text.replace('data-platform="ios"', 'data-platform="%s"' % main_platform).replace('"platforms": ["ios"]', '"platforms": ["%s"]' % main_platform)
    name, codes = named(argv)
    if name:
        text = text.replace('"product": "Product name"', '"product": %s' % script_json(name), 1).replace('<title>Product · Options</title>', '<title>%s · Options</title>' % html.escape(name), 1)
    if codes:
        text = text.replace('"languages": ["en"]', '"languages": ["%s"]' % codes[0]).replace('{ "en": {} }', '{ "%s": {} }' % codes[0]).replace('<html lang="en">', '<html lang="%s">' % codes[0])
    write_inside(design, dest, text)
    css = os.path.join(design, 'options.css')
    if not os.path.lexists(css):
        write_inside(design, css, '/* The three designs\' own styles: colours only as var(--color-…), so every palette works on every design. */\n')
    print('created %s for %s. Draw each design once, with colour variables; write each palette as values.' % (dest, main_platform))
    return 0


def structure_page(design, argv=()):
    """The grey-block page that answers a question about structure, before anything is designed."""
    dest = os.path.join(design, 'structure.html')
    if os.path.lexists(dest):
        print('kept %s (it exists)' % dest)
        return 0
    for name in ('structure.css', 'structure.js'):
        os.makedirs(os.path.join(design, 'kit'), exist_ok=True)
        write_inside(design, os.path.join(design, 'kit', name), open(os.path.join(KIT, name), 'rb').read())
    text = open(os.path.join(TEMPLATES, 'structure.html'), encoding='utf-8').read()
    argv = list(argv)
    name, codes = named(argv)
    if name:
        text = text.replace('"title": "Product: the structure"', '"title": %s' % script_json(name), 1).replace('<title>Product · Structure</title>', '<title>%s</title>' % html.escape(name), 1)
    if codes:
        text = text.replace('<html lang="en">', '<html lang="%s">' % codes[0])
    write_inside(design, dest, text)
    takes = open(os.path.join(KIT, 'structure.js'), encoding='utf-8').read().split('*/')[0].split('\n', 1)[1]
    print('created %s. Edit its #structure block, then: capture.mjs %s <folder outside it> --structure\n%s' % (dest, design, takes.rstrip()))
    return 0


def main(argv):
    if '-h' in argv or '--help' in argv:
        print(__doc__)
        return 0
    if len(argv) > 1 and argv[1].startswith('-'):
        print('error: %r is not a folder name' % argv[1])
        return 2
    if argv[:1] == ['version']:
        print(version())
        return 0
    if len(argv) == 2 and argv[0] == 'install':
        return install(argv[1])
    if len(argv) >= 2 and argv[0] == 'docs':
        return docs(argv[1], argv[2:])
    if len(argv) >= 2 and argv[0] == 'design':
        return design_page(argv[1], argv[2:])
    if len(argv) >= 2 and argv[0] == 'options':
        return options_page(argv[1], argv[2:])
    if len(argv) >= 2 and argv[0] == 'structure':
        return structure_page(argv[1], argv[2:])
    if len(argv) == 2 and argv[0] == 'palette':
        return system(argv[1], [])
    if argv[:1] in (['page'], ['system'], ['components']):
        print('error: the design is one file now. Use: kit.py design DESIGN_DIR (the page) and kit.py palette DESIGN_DIR (its tokens and tables)')
        return 2
    print(__doc__)
    return 2


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, OSError, RecursionError) as e:
        print('error: %s' % e)
        sys.exit(2)
