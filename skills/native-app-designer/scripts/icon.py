#!/usr/bin/env python3
"""Check the app icon's drawing and write the files each platform is built from. Standard library only.

  icon.py check ICON.svg                       is it a master that stays sharp at any size and can be split in layers?
  icon.py build ICON.svg [--platforms ios,android,tvos,watchos]
                                               only the design's own platforms, read from ../design.spec.json; name them when there is none.
                                               Beside it: apple/AppIcon.icon (drag it into Xcode) and one SVG per layer, watch/ (1088),
                                               android/ (foreground, background and monochrome, 108 × 108, and res/ with the
                                               vector drawables and the adaptive icon, ready to copy), tvos/ (800 × 480)

The master is docs/design/icon/app-icon.svg: a square SVG with viewBox="0 0 1024 1024", square corners, and one <g id> per
layer straight under <svg>, from back to front: <g id="0-background">, <g id="1-hills">, <g id="2-sun">. A shape that touches
an edge goes on 256 past it (342 at the sides when there is an Apple TV, whose icon is wide): Apple crops it, and Android,
whose launcher moves the layers, needs it. app-icon-dark.svg is the
same drawing in its dark colours; app-icon-mono.svg, one colour on nothing (no background; only what is opaque counts, so a detail is a gap), when the picture
needs a detail that lives inside a layer: the one this script makes paints each layer in a single tint.
PNG files for a store and a sheet at real sizes come from capture.mjs --icon.
"""
import copy
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import write_inside  # noqa: E402

ROOT = ['']
NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)
KNOWN = {'ios', 'ipados', 'macos', 'tvos', 'watchos', 'android'}
FOLDERS = {'apple': {'ios', 'ipados', 'macos', 'watchos'}, 'watch': {'watchos'}, 'tvos': {'tvos'}, 'android': {'android'}, 'google-play': {'android'}}
PAINT = {'fill', 'stroke', 'stroke-width', 'fill-rule', 'fill-opacity', 'opacity'}
SHAPES = {'path', 'rect', 'circle', 'ellipse', 'polygon', 'polyline', 'line'}
BANNED = {'text': 'text: turn it into outlines, an SVG does not carry its font', 'image': 'a bitmap: it is not sharp at every size',
          'filter': 'a filter: the system adds the blur, the shadow and the shine', 'foreignObject': 'HTML inside', 'style': 'a style sheet: write each fill on its shape',
          'script': 'a script', 'mask': 'a mask: draw the final shape', 'clipPath': 'a clipping path: draw the final shape', 'use': 'a reference: draw the shape itself', 'pattern': 'a pattern'}


def tag(el):
    return el.tag.split('}')[-1] if isinstance(el.tag, str) else ''


def load(path):
    raw = open(path, encoding='utf-8').read()
    if '<!ENTITY' in raw or '<!DOCTYPE' in raw:
        raise ValueError('%s has a document type: a plain SVG has none' % path)
    root = ET.fromstring(raw)
    if tag(root) != 'svg':
        raise ValueError('%s is not an SVG' % path)
    return root


def layers(root):
    return [g for g in root if tag(g) == 'g' and g.get('id')]


def chosen(path, argv):
    """The platforms to build for: the ones named, or the design's own. Never a guess: nobody wants files for a store they don't use."""
    if '--platforms' in argv:
        asked = [x for x in ''.join(argv[argv.index('--platforms') + 1:][:1]).split(',') if x]
    else:
        spec = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(path))), 'design.spec.json')
        asked = json.load(open(spec, encoding='utf-8')).get('platforms') or [] if os.path.exists(spec) else []
    if not asked:
        return None
    wrong = sorted(set(asked) - KNOWN)
    if wrong:
        raise ValueError('unknown platform: %s (one or more of %s)' % (', '.join(wrong), ', '.join(sorted(KNOWN))))
    return set(asked)


def check(path, mono=False, platforms=None):
    root, bad, note = load(path), [], []
    box = [float(x) for x in re.split(r'[\s,]+', (root.get('viewBox') or '').strip()) if x]
    if box != [0, 0, 1024, 1024]:
        bad.append('viewBox is %r: draw on "0 0 1024 1024", so one unit is one pixel of the largest size' % root.get('viewBox'))
    for el in root.iter():
        name = tag(el)
        if name in BANNED:
            bad.append('<%s>, %s' % (name, BANNED[name]))
        for k, v in el.attrib.items():
            if 'var(' in v or 'currentColor' in v:
                bad.append('<%s %s="%s">: a delivered icon has its final colours, written on each shape' % (name, k, v))
            if k in ('filter', 'mask', 'clip-path', 'class', 'style') or 'blur' in v:
                bad.append('<%s> uses %s: keep plain shapes with a fill' % (name, k))
            if el is root and k in PAINT:
                bad.append('<svg %s>: each layer is delivered on its own and loses it, write it on each shape' % k)
        if name in SHAPES and el.get('stroke') not in (None, 'none'):
            note.append('<%s> has a stroke: outline it, so it keeps its weight when a tool scales or fills the layer' % name)
        if name == 'path' and max([len(x) for x in re.findall(r'\.(\d+)', el.get('d', ''))] or [0]) > 3:
            note.append('a path has more than three decimals: it was traced or exported untidily, draw it on the grid')
    if mono:
        return sorted(set(bad)), sorted(set(note))
    ls, loose = layers(root), [tag(e) for e in root if tag(e) in SHAPES]
    if len(ls) < 2:
        bad.append('%d layer(s): one <g id="0-…"> for the background and at least one for what stands on it' % len(ls))
    if loose:
        bad.append('%d shape(s) outside a layer: put each in its <g id>' % len(loose))
    if len(ls) > 5:
        bad.append('%d layers: Apple takes up to four groups over the background, Apple TV five layers in all' % len(ls))
    if ls:
        full = next((s for s in ls[0].iter() if tag(s) in SHAPES), None)
        covers = full is not None and ((tag(full) == 'rect' and float(full.get('x', 0)) <= 0 and float(full.get('y', 0)) <= 0 and float(full.get('width', 0)) >= 1024 and float(full.get('height', 0)) >= 1024)
                                       or (tag(full) == 'path' and re.match(r'^M\s*(-\d+|0)[ ,]+(-\d+|0)\s*[Hh]', full.get('d', ''))))
        if not covers:
            bad.append('the first layer does not cover the whole square: a background is opaque and reaches every edge')
        if full is not None and (full.get('rx') or full.get('ry')):
            bad.append('the background has round corners: the system cuts the shape, on every platform a different one')
        if any(float(s.get('opacity', 1)) < 1 or float(s.get('fill-opacity', 1)) < 1 for s in ls[0].iter()):
            bad.append('the background is translucent: it must be opaque')
        if (platforms is None or 'android' in platforms) and not reaches(ls[0]) and (len([s for s in ls[0].iter() if tag(s) in SHAPES]) > 1 or 'url(' in ET.tostring(ls[0], encoding='unicode')):
            note.append('the background has a drawing or a gradient and stops at the edge: take it 256 past (from -256 to 1280), or on Android it comes out larger than the rest')
    for g in ls[1:] if platforms and 'tvos' in platforms else []:
        if any(-341 < min(xs) <= 0 or 1024 <= max(xs) < 1365 for xs in map(sides, g.iter()) if xs):
            note.append('%s reaches the edge and stops short of the Apple TV icon\'s sides: take it 342 past, left and right' % g.get('id'))
    dark = os.path.join(os.path.dirname(os.path.abspath(path)), 'app-icon-dark.svg')
    if os.path.basename(path) == 'app-icon.svg' and os.path.exists(dark):
        a, b = [g.get('id') for g in ls], [g.get('id') for g in layers(load(dark))]
        if a != b:
            bad.append('app-icon-dark.svg has other layers (%s): the same ones, in the same order (%s)' % (', '.join(b), ', '.join(a)))
    return sorted(set(bad)), sorted(set(note))


def reaches(group):
    """Does the background go on 256 past the square, as Android's moving layers need?"""
    for s in group.iter():
        if tag(s) == 'rect' and float(s.get('x', 0)) <= -256 and float(s.get('y', 0)) <= -256 and float(s.get('width', 0)) >= 1536 and float(s.get('height', 0)) >= 1536:
            return True
        if tag(s) == 'path' and re.match(r'^M\s*-256[ ,]+-256\s*H\s*1280\s*V\s*1280\s*H\s*-256', s.get('d', '')):
            return True
    return False


def sides(s):
    """The horizontal positions a rectangle or a path names outright (M, H): enough to see where an edge stops."""
    if tag(s) == 'rect':
        x = float(s.get('x', 0))
        return [x, x + float(s.get('width', 0))]
    return [float(a or b) for a, b in re.findall(r'M\s*(-?[\d.]+)|H\s*(-?[\d.]+)', s.get('d', ''))] if tag(s) == 'path' else []


def outline(s):
    """A plain shape as path data, or None when it is not one Android can take as it is."""
    f, k = lambda n, d=0: float(s.get(n, d)), tag(s)
    if s.get('transform') or s.get('stroke') not in (None, 'none'):
        return None
    if k == 'path':
        return s.get('d')
    if k == 'rect':
        x, y, w, h, r = f('x'), f('y'), f('width'), f('height'), f('rx', s.get('ry', 0))
        r = min(r, w / 2, h / 2)
        if not r:
            return 'M%g %gH%gV%gH%gZ' % (x, y, x + w, y + h, x)
        return 'M%g %gH%gA%g %g 0 0 1 %g %gV%gA%g %g 0 0 1 %g %gH%gA%g %g 0 0 1 %g %gV%gA%g %g 0 0 1 %g %gZ' % (
            x + r, y, x + w - r, r, r, x + w, y + r, y + h - r, r, r, x + w - r, y + h, x + r, r, r, x, y + h - r, y + r, r, r, x + r, y)
    if k in ('circle', 'ellipse'):
        a, b = (f('r'), f('r')) if k == 'circle' else (f('rx'), f('ry'))
        return 'M%g %gA%g %g 0 1 1 %g %gA%g %g 0 1 1 %g %gZ' % (f('cx') - a, f('cy'), a, b, f('cx') + a, f('cy'), a, b, f('cx') - a, f('cy'))
    if k == 'polygon':
        n = re.findall(r'-?[\d.]+', s.get('points', ''))
        return 'M' + ' L'.join('%s %s' % c for c in zip(n[::2], n[1::2])) + 'Z'
    return None


def drawable(groups, wide):
    """An Android vector drawable, or None when a gradient, a transform or a stroke needs Android Studio's own import."""
    rows = []
    for g in groups:
        if g.get('transform') or g.get('stroke') not in (None, 'none') or g.attrib.keys() & {'fill-rule', 'fill-opacity'}:
            return None
        for s in g.iter():
            if s is not g and tag(s) == 'g' and s.attrib.keys() & {'transform', 'opacity', 'fill', 'fill-opacity', 'fill-rule', 'stroke'}:
                return None
            if tag(s) not in SHAPES:
                continue
            d, fill = outline(s), s.get('fill') or g.get('fill') or '#000000'
            if d is None or not re.match(r'^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$', fill):
                return None
            fill = '#FF' + (fill[1:] if len(fill) == 7 else ''.join(c * 2 for c in fill[1:])).upper()
            alpha = float(s.get('opacity', 1)) * float(s.get('fill-opacity', 1)) * float(g.get('opacity', 1))
            rows.append('        <path android:fillColor="%s"%s%s\n            android:pathData="%s" />' % (
                fill, '' if alpha == 1 else ' android:fillAlpha="%g"' % alpha, ' android:fillType="evenOdd"' if s.get('fill-rule') == 'evenodd' else '', ' '.join(d.split())))
    side, move = (1536, 256) if wide else (1024, 0)
    return ('<vector xmlns:android="http://schemas.android.com/apk/res/android"\n    android:width="108dp" android:height="108dp"\n'
            '    android:viewportWidth="%d" android:viewportHeight="%d">\n    <group android:translateX="%d" android:translateY="%d">\n%s\n    </group>\n</vector>\n' % (side, side, move, move, '\n'.join(rows)))


def write(folder, name, text):
    path = os.path.join(folder, name)
    write_inside(ROOT[0], path, text)
    return path


def flat(group):
    """The background's one colour as Icon Composer writes it, or None when it is a drawing."""
    shapes = [s for s in group.iter() if tag(s) in SHAPES]
    fill = shapes[0].get('fill', '') if len(shapes) == 1 else ''
    return 'srgb:%s,1.00000' % ','.join('%.5f' % (int(fill[i:i + 2], 16) / 255) for i in (1, 3, 5)) if re.match(r'^#[0-9a-fA-F]{6}$', fill) else None


def composer(folder, ls, defs, dark):
    """AppIcon.icon, the document Icon Composer opens and Xcode builds: the ground and one group per layer, front first."""
    base, made, dl = os.path.join(folder, 'apple', 'AppIcon.icon'), [], layers(dark) if dark is not None else []
    dd = [e for e in dark if tag(e) == 'defs'] if dark is not None else []
    same = lambda a, b: ET.tostring(a).split() == ET.tostring(b).split()
    ground, night = flat(ls[0]), flat(dl[0]) if dl else None
    body = ls[1:] if ground and (night or not dl) else ls
    doc = {}
    if body is not ls:
        doc['fill-specializations'] = [{'value': {'solid': ground}}] + ([{'appearance': 'dark', 'value': {'solid': night}}] if night else [])
    groups = []
    for g in body:
        name, twin = g.get('id'), next((x for x in dl if x.get('id') == g.get('id')), None)
        made.append(save(os.path.join(base, 'Assets'), name + '.svg', svg(1024, 1024, '0 0 1024 1024', [g], defs)))
        layer = {'name': name, 'image-name': name + '.svg'}
        if twin is not None and not same(g, twin):
            made.append(save(os.path.join(base, 'Assets'), name + '-dark.svg', svg(1024, 1024, '0 0 1024 1024', [twin], dd)))
            layer = {'name': name, 'image-name-specializations': [{'value': name + '.svg'}, {'appearance': 'dark', 'value': name + '-dark.svg'}]}
        groups.insert(0, {'layers': [layer], 'shadow': {'kind': 'neutral', 'opacity': .4}, 'specular': True, 'translucency': {'enabled': False, 'value': .5}})
    if len(groups) > 4:
        last = groups.pop()
        groups[-1]['layers'] += last['layers']
    doc.update({'groups': groups, 'supported-platforms': {'squares': 'shared'}})
    return made + [write(base, 'icon.json', json.dumps(doc, indent=2) + '\n')]


def svg(width, height, view, children, defs=()):
    out = ET.Element('{%s}svg' % NS, {'width': str(width), 'height': str(height), 'viewBox': view})
    for d in defs:
        out.append(copy.deepcopy(d))
    for c in children:
        out.append(copy.deepcopy(c))
    return out


def save(folder, name, el):
    return write(folder, name, ET.tostring(el, encoding='unicode') + '\n')


def recolour(group, colour, opacity):
    g = copy.deepcopy(group)
    for s in g.iter():
        for k in ('fill', 'stroke'):
            if s.get(k) not in (None, 'none'):
                s.set(k, colour)
    g.set('opacity', '%g' % opacity)
    return g


def build(path, platforms):
    folder, root, made = os.path.dirname(os.path.abspath(path)), load(path), []
    ROOT[0] = folder
    defs, ls = [e for e in root if tag(e) == 'defs'], layers(root)
    back, front = ls[0], ls[1:]
    dark = os.path.join(folder, 'app-icon-dark.svg')
    if platforms & {'ios', 'ipados', 'macos', 'watchos'}:
        for g in ls:
            made.append(save(os.path.join(folder, 'apple'), g.get('id') + '.svg', svg(1024, 1024, '0 0 1024 1024', [g], defs)))
        if os.path.exists(dark):
            d = load(dark)
            for g in layers(d):
                made.append(save(os.path.join(folder, 'apple', 'dark'), g.get('id') + '.svg', svg(1024, 1024, '0 0 1024 1024', [g], [e for e in d if tag(e) == 'defs'])))
        made += composer(folder, ls, defs, load(dark) if os.path.exists(dark) else None)
    if 'watchos' in platforms:
        for g in ls:
            made.append(save(os.path.join(folder, 'watch'), g.get('id') + '.svg', svg(1088, 1088, '0 0 1024 1024', [g], defs)))
    if 'android' in platforms:
        a, wide = os.path.join(folder, 'android'), '-256 -256 1536 1536'
        made.append(save(a, 'ic_launcher_background.svg', svg(108, 108, wide if reaches(back) else '0 0 1024 1024', [back], defs)))
        made.append(save(a, 'ic_launcher_foreground.svg', svg(108, 108, wide, front, defs)))
        mono = os.path.join(folder, 'app-icon-mono.svg')
        if os.path.exists(mono):
            m = load(mono)
            steps = [e for e in m if tag(e) != 'defs']
            made.append(save(a, 'ic_launcher_monochrome.svg', svg(108, 108, wide, steps, [e for e in m if tag(e) == 'defs'])))
        else:
            steps = [recolour(g, '#000000', 1 if len(front) == 1 else .3 + .7 * i / (len(front) - 1)) for i, g in enumerate(front)]
            made.append(save(a, 'ic_launcher_monochrome.svg', svg(108, 108, wide, steps)))
        res = {'background': drawable([back], reaches(back)), 'foreground': drawable(front, True), 'monochrome': drawable(steps, True)}
        if all(res.values()):
            made += [write(os.path.join(a, 'res', 'drawable'), 'ic_launcher_%s.xml' % k, v) for k, v in res.items()]
            both = '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n%s\n</adaptive-icon>\n' % '\n'.join('    <%s android:drawable="@drawable/ic_launcher_%s" />' % (k, k) for k in res)
            made += [write(os.path.join(a, 'res', 'mipmap-anydpi-v26'), n + '.xml', both) for n in ('ic_launcher', 'ic_launcher_round')]
        else:
            print('note  android/res not written: a gradient, a transform or a stroke needs Android Studio › New › Vector Asset, with the three SVG')
    if 'tvos' in platforms:
        t = svg(800, 480, '0 0 1024 1024', [back], defs)
        t.set('preserveAspectRatio', 'none')
        made.append(save(os.path.join(folder, 'tvos'), back.get('id') + '.svg', t))
        for g in front:
            made.append(save(os.path.join(folder, 'tvos'), g.get('id') + '.svg', svg(800, 480, '-341.33 0 1706.67 1024', [g], defs)))
    return made


def main(argv):
    if len(argv) < 2 or argv[0] not in ('check', 'build') or '-h' in argv or '--help' in argv:
        print(__doc__)
        return 0 if '-h' in argv or '--help' in argv else 2
    if os.path.isdir(argv[1]):
        inside = [os.path.join(argv[1], *x) for x in (('icon', 'app-icon.svg'), ('app-icon.svg',))]
        argv[1] = next((x for x in inside if os.path.exists(x)), inside[0])
    mono = os.path.basename(argv[1]) == 'app-icon-mono.svg'
    if mono and argv[0] == 'build':
        raise ValueError('build takes app-icon.svg: it picks the dark and the one-colour drawings up from the same folder')
    asked = chosen(argv[1], argv)
    if argv[0] == 'build' and not asked:
        raise ValueError('which platforms? There is no design.spec.json beside icon/ that says so: add --platforms, for example --platforms ios')
    bad, note = check(argv[1], mono, asked)
    for x in bad:
        print('FAIL  ' + x)
    for x in note:
        print('note  ' + x)
    if bad:
        return 1
    print('ok    %s: %s, only shapes. Not measured: thin pieces, the 939 circle and the lightness between layers' % (argv[1], 'one colour' if mono else '%d layers, square' % len(layers(load(argv[1])))))
    if argv[0] == 'build':
        print('for   ' + ', '.join(sorted(asked)))
        for p in build(argv[1], asked):
            print('wrote ' + os.path.relpath(p, os.path.dirname(os.path.abspath(argv[1]))))
        for name, use in FOLDERS.items():
            if not use & asked and os.path.isdir(os.path.join(ROOT[0], name)):
                print('note  %s/ is here from before and none of these platforms uses it' % name)
        print('NOT RUN  how it looks: capture.mjs --icon draws it at real sizes, cut as each system cuts it')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, OSError, ET.ParseError) as e:
        print('error: %s' % e)
        sys.exit(2)
