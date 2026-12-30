#!/usr/bin/env python3
"""Read a product's PALETTE.md (the YAML layout of Google's DESIGN.md format) and check it or generate from it. Standard library only.

  tokens.py check   PALETTE.md [--platforms ios,android]
                                              structure, references, light and dark parity, the contrast of every pair
                                              and, with Android in play, every Material role the kit draws with
  tokens.py roles   PALETTE.md [--seed "#RRGGBB"] [--all]
                                              the Material colour roles PALETTE.md lacks, derived from the product's
                                              primary, as a block to paste under colors: (it writes nothing)
  tokens.py css     PALETTE.md [-o tokens.css] the tokens as CSS custom properties, one block per appearance
  tokens.py swift   PALETTE.md -o DIR [--prefix Brand]            DesignTokens.swift and an asset catalogue's colour sets
  tokens.py compose PALETTE.md -o DIR [--package com.example.ui]  Color.kt, Shape.kt, Type.kt, Theme.kt
  tokens.py json    PALETTE.md                 the parsed token tree, as JSON

Conventions this skill adds inside the format (references/design-system.md explains them):
  colors.light / colors.dark         every colour that changes with the appearance, the same names in both
  colors.light-hc / colors.dark-hc   optional: the values under Increase Contrast; a missing name falls back
  colors.ios / .macos / .tvos / .watchos / .android
                                     optional, the person's decision: what one platform adds or changes, each with
                                     light, dark (and -hc); Android's holds Material's roles
  colors.roles (.android, .ios…)     optional: the names the platforms draw with, mapped onto the person's own colour
                                     names, e.g. primary: "{colors.light.brand}"
  typography.ios / .macos / .tvos / .watchos / .android optional groups per platform; flat styles apply to all
  A length in px is a point on Apple platforms and a dp on Android. Text sizes are pt and sp.
  components.<name> with textColor and backgroundColor is a contrast pair. Optional keys on it:
      minContrast: 3 | 4.5 | 7   (default 4.5)      over: "{colors.light.<surface>}"  what a translucent background sits on
"""
import json
import math
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contrast import ColorError, flatten, luminance, parse_color, ratio, suggest, to_hex  # noqa: E402

MODES = ('light', 'dark', 'light-hc', 'dark-hc')
MAX_BYTES = 5_000_000
UNSAFE = re.compile(r'[;{}<>\\`$"\']|/\*|\*/|url\s*\(|@|expression\s*\(|[\r\n]', re.I)
EASINGS = ('linear', 'ease', 'ease-in', 'ease-out', 'ease-in-out')
PLATFORM_SECTIONS = ('ios', 'macos', 'tvos', 'watchos', 'android')
PLATFORM_SELECTOR = {'ios': ['ios', 'ipados'], 'macos': ['macos'], 'tvos': ['tvos'], 'watchos': ['watchos'], 'android': ['android']}
MD_BASELINE = {
    'primary': ('P', '#6750A4', '#D0BCFF'), 'on-primary': ('P', '#FFFFFF', '#381E72'),
    'primary-container': ('P', '#EADDFF', '#4F378B'), 'on-primary-container': ('P', '#4F378B', '#EADDFF'),
    'inverse-primary': ('P', '#D0BCFF', '#6750A4'), 'surface-tint': ('P', '#6750A4', '#D0BCFF'),
    'secondary': ('S', '#625B71', '#CCC2DC'), 'on-secondary': ('S', '#FFFFFF', '#332D41'),
    'secondary-container': ('S', '#E8DEF8', '#4A4458'), 'on-secondary-container': ('S', '#4A4458', '#E8DEF8'),
    'tertiary': ('T', '#7D5260', '#EFB8C8'), 'on-tertiary': ('T', '#FFFFFF', '#492532'),
    'tertiary-container': ('T', '#FFD8E4', '#633B48'), 'on-tertiary-container': ('T', '#633B48', '#FFD8E4'),
    'error': ('E', '#B3261E', '#F2B8B5'), 'on-error': ('E', '#FFFFFF', '#601410'),
    'error-container': ('E', '#F9DEDC', '#8C1D18'), 'on-error-container': ('E', '#8C1D18', '#F9DEDC'),
    'background': ('N', '#FEF7FF', '#141218'), 'on-background': ('N', '#1D1B20', '#E6E0E9'),
    'surface': ('N', '#FEF7FF', '#141218'), 'on-surface': ('N', '#1D1B20', '#E6E0E9'),
    'surface-variant': ('NV', '#E7E0EC', '#49454F'), 'on-surface-variant': ('NV', '#49454F', '#CAC4D0'),
    'surface-dim': ('N', '#DED8E1', '#141218'), 'surface-bright': ('N', '#FEF7FF', '#3B383E'),
    'surface-container-lowest': ('N', '#FFFFFF', '#0F0D13'), 'surface-container-low': ('N', '#F7F2FA', '#1D1B20'),
    'surface-container': ('N', '#F3EDF7', '#211F26'), 'surface-container-high': ('N', '#ECE6F0', '#2B2930'),
    'surface-container-highest': ('N', '#E6E0E9', '#36343B'),
    'inverse-surface': ('N', '#322F35', '#E6E0E9'), 'inverse-on-surface': ('N', '#F5EFF7', '#322F35'),
    'outline': ('NV', '#79747E', '#938F99'), 'outline-variant': ('NV', '#CAC4D0', '#49454F'),
    'scrim': ('-', '#000000', '#000000'),
}
PALETTE_CHROMA = {'P': 1.0, 'S': 1 / 3, 'T': 1 / 2, 'N': 1 / 12, 'NV': 1 / 6}
SECTIONS = ['Overview', 'Colors', 'Typography', 'Layout', 'Elevation & Depth', 'Shapes', 'Motion & Micro-interaction',
            'Voice & Content Strategy', 'Components', "Do's and Don'ts"]
ALIASES = {'Brand & Style': 'Overview', 'Layout & Spacing': 'Layout', 'Elevation': 'Elevation & Depth',
           'Motion & Micro-interactions': 'Motion & Micro-interaction', 'Motion': 'Motion & Micro-interaction'}
M3_ROLES = ['primary', 'on-primary', 'primary-container', 'on-primary-container', 'inverse-primary', 'secondary',
            'on-secondary', 'secondary-container', 'on-secondary-container', 'tertiary', 'on-tertiary',
            'tertiary-container', 'on-tertiary-container', 'background', 'on-background', 'surface', 'on-surface',
            'surface-variant', 'on-surface-variant', 'surface-tint', 'inverse-surface', 'inverse-on-surface', 'error',
            'on-error', 'error-container', 'on-error-container', 'outline', 'outline-variant', 'scrim',
            'surface-bright', 'surface-dim', 'surface-container', 'surface-container-high',
            'surface-container-highest', 'surface-container-low', 'surface-container-lowest']
M3_TYPE = ['display-large', 'display-medium', 'display-small', 'headline-large', 'headline-medium', 'headline-small',
           'title-large', 'title-medium', 'title-small', 'body-large', 'body-medium', 'body-small', 'label-large',
           'label-medium', 'label-small']
M3_SHAPES = ['extra-small', 'small', 'medium', 'large', 'extra-large']


def _strip_comment(line):
    out, quote = [], None
    for i, ch in enumerate(line):
        if quote:
            if ch == quote:
                quote = None
        elif ch in '"\'':
            quote = ch
        elif ch == '#' and (i == 0 or line[i - 1] in ' \t'):
            break
        out.append(ch)
    return ''.join(out).rstrip()


def _scalar(text):
    t = text.strip()
    if len(t) >= 2 and t[0] == t[-1] and t[0] in '"\'':
        return t[1:-1].replace('\\"', '"') if t[0] == '"' else t[1:-1].replace("''", "'")
    if t.startswith('[') and t.endswith(']'):
        return [_scalar(p) for p in t[1:-1].split(',') if p.strip()]
    if t == '{}':
        return {}
    if t == '[]':
        return []
    if t in ('', '~', 'null'):
        return None
    if re.fullmatch(r'-?\d+', t):
        return int(t)
    if re.fullmatch(r'-?\d+\.\d+', t):
        return float(t)
    return t


def parse_yaml(text):
    lines = []
    for raw in text.split('\n'):
        if raw.strip() == '' or raw.lstrip().startswith('#'):
            lines.append((None, ''))
        else:
            clean = _strip_comment(raw)
            lines.append((len(clean) - len(clean.lstrip(' ')), clean.strip()) if clean.strip() else (None, ''))
    raws = text.split('\n')
    pos = 0

    def skip():
        nonlocal pos
        while pos < len(lines) and lines[pos][0] is None:
            pos += 1

    def block_scalar(indent, style):
        nonlocal pos
        parts = []
        while pos < len(lines):
            raw = raws[pos]
            if raw.strip() == '':
                parts.append('')
                pos += 1
                continue
            if len(raw) - len(raw.lstrip(' ')) <= indent:
                break
            parts.append(raw.strip())
            pos += 1
        while parts and parts[-1] == '':
            parts.pop()
        return ('\n' if style.startswith('|') else ' ').join(parts)

    def value_after(indent, rest):
        nonlocal pos
        if rest in ('>', '>-', '|', '|-', '>+', '|+'):
            return block_scalar(indent, rest)
        if rest != '':
            return _scalar(rest)
        skip()
        if pos < len(lines) and lines[pos][0] is not None and lines[pos][0] > indent:
            return node(lines[pos][0])
        if pos < len(lines) and lines[pos][0] == indent and lines[pos][1].startswith('- '):
            return node(indent)
        return None

    def node(indent):
        nonlocal pos
        skip()
        if pos >= len(lines):
            return None
        if lines[pos][1].startswith('- ') or lines[pos][1] == '-':
            items = []
            while pos < len(lines):
                skip()
                if pos >= len(lines) or lines[pos][0] != indent or not lines[pos][1].startswith('-'):
                    break
                body = lines[pos][1][1:].strip()
                m = re.match(r'^([^\s:"\'][^:]*):(\s+(.*))?$', body)
                if m:
                    lines[pos] = (indent + 2, body)
                    items.append(node(indent + 2))
                else:
                    pos += 1
                    items.append(_scalar(body))
            return items
        result = {}
        while pos < len(lines):
            skip()
            if pos >= len(lines) or lines[pos][0] != indent:
                break
            m = re.match(r'^("[^"]*"|\'[^\']*\'|[^:]+):(?:\s+(.*))?$', lines[pos][1])
            if not m:
                raise ValueError('line %d: expected "key: value", found %r' % (pos + 1, lines[pos][1]))
            key = str(_scalar(m.group(1)))
            if key in result:
                raise ValueError('line %d: the key %r appears twice' % (pos + 1, key))
            pos += 1
            result[key] = value_after(indent, (m.group(2) or '').strip())
        return result

    skip()
    return node(lines[pos][0]) if pos < len(lines) else {}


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


def weight(value):
    """A font weight from 1 to 1000, or None."""
    s = str(value).strip()
    return int(s) if re.fullmatch(r'\d{1,4}', s) and 1 <= int(s) <= 1000 else None


def bezier(fn):
    """The four numbers of cubic-bezier(a, b, c, d), or None."""
    m = re.fullmatch(r'cubic-bezier\(([^)]*)\)', str(fn).strip())
    nums = [p.strip() for p in m.group(1).split(',')] if m else []
    return [float(p) for p in nums] if len(nums) == 4 and all(re.fullmatch(r'-?\d+(\.\d+)?', p) for p in nums) else None


def safety_errors(tokens):
    """Values that could break out of what is generated from them. check() reports them; the generators refuse them."""
    errors = []
    for group in ('colors', 'typography', 'rounded', 'spacing', 'motion'):
        for path_, value in flat(tokens.get(group) or {}, group + '.').items():
            text = str(value)
            if re.fullmatch(r'\{[\w.-]+\}', text.strip()):
                continue
            quotes_allowed = group == 'typography'
            if (re.search(r'[;{}<>\\`$]|/\*|\*/|url\s*\(|@|expression\s*\(|[\r\n]', text, re.I) if quotes_allowed else UNSAFE.search(text)):
                errors.append('%s: %r holds characters that cannot be written into a style sheet or source code' % (path_, text[:60]))
            elif path_.endswith('.fontWeight') and weight(value) is None:
                errors.append('%s: %r is not a weight from 1 to 1000' % (path_, text[:40]))
            elif path_.endswith('.timingFunction') and text.strip() not in EASINGS and bezier(text) is None:
                errors.append('%s: %r is not linear, ease, ease-in, ease-out, ease-in-out or cubic-bezier with four numbers' % (path_, text[:60]))
    return errors


def refuse_unsafe(tokens):
    errors = safety_errors(tokens)
    if errors:
        raise ValueError('nothing was generated: ' + '; '.join(errors[:4]) + (' (and %d more)' % (len(errors) - 4) if len(errors) > 4 else ''))


def load(path):
    """Return (tokens, body, headings): the merged token tree, the prose and its level-two headings in order."""
    if os.path.getsize(path) > MAX_BYTES:
        raise ValueError('%s is larger than %d MB: not read' % (path, MAX_BYTES // 1000000))
    text = open(path, encoding='utf-8').read()
    tokens, body = {}, text
    if text.startswith('---\n'):
        end = text.find('\n---', 4)
        if end < 0:
            raise ValueError('the front matter is not closed with a line of ---')
        tokens = parse_yaml(text[4:end]) or {}
        body = text[end + 4:]
    for block in re.findall(r'```ya?ml\n(.*?)```', body, re.S):
        for key, value in (parse_yaml(block) or {}).items():
            if key in tokens:
                raise ValueError('the top-level key %r is defined twice' % key)
            tokens[key] = value
    headings = re.findall(r'^## +(.+?)\s*$', re.sub(r'```.*?```', '', body, flags=re.S), re.M)
    return tokens, body, headings


def flat(tree, prefix=''):
    out = {}
    for key, value in (tree or {}).items():
        path = prefix + key
        if isinstance(value, dict):
            out.update(flat(value, path + '.'))
        else:
            out[path] = value
    return out


def lookup(tokens, path):
    node = tokens
    for part in path.split('.'):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def resolve(tokens, value, mode=None, depth=0):
    """Follow {a.b.c} references. With a mode, a reference into colors.light (or colors.<platform>.light) is read
    from that mode instead; a platform's reference falls back to the shared colour of the same name."""
    while isinstance(value, str) and re.fullmatch(r'\{[^{}]+\}', value.strip()) and depth < 20:
        path = value.strip()[1:-1]
        m = re.fullmatch(r'colors\.(?:(ios|macos|tvos|watchos|android)\.)?light\.(.+)', path) if mode else None
        if m:
            platform, name = m.group(1), m.group(2)
            for prefix in (['colors.%s.' % platform] if platform else []) + ['colors.']:
                found = next((prefix + c + '.' + name for c in ([mode] if mode in ('light', 'dark') else [mode, mode[:-3]])
                              if lookup(tokens, prefix + c + '.' + name) is not None), None)
                if found:
                    path = found
                    break
        value = lookup(tokens, path)
        depth += 1
    return value


def _layer(section, mode):
    """The colours a section (colors, or colors.<platform>) gives an appearance, the -hc values over their base."""
    base = mode[:-3] if mode.endswith('-hc') else mode
    out = {k: v for k, v in ((section or {}).get(base) or {}).items() if not isinstance(v, dict)}
    if mode.endswith('-hc'):
        out.update({k: v for k, v in ((section or {}).get(mode) or {}).items() if not isinstance(v, dict)})
    return out


def mode_colors(tokens, mode, platform=None):
    """Every colour of an appearance: the top-level ones, then the mode's, then what the platform adds or changes."""
    colors = tokens.get('colors') or {}
    out = {k: v for k, v in colors.items() if not isinstance(v, dict)}
    out.update(_layer(colors, mode))
    if platform:
        out.update(_layer(colors.get(platform), mode))
    return {k: resolve(tokens, v, mode) for k, v in out.items()}


def aliases(tokens, mode, platform=None):
    """colors.roles: the names the platforms draw with (primary, on-surface, Material's roles) mapped onto the
    person's own colour names; colors.roles.<platform> holds what only that platform maps."""
    section = (tokens.get('colors') or {}).get('roles') or {}
    out = {k: v for k, v in section.items() if not isinstance(v, dict)}
    if platform and isinstance(section.get(platform), dict):
        out.update({k: v for k, v in section[platform].items() if not isinstance(v, dict)})
    return {k: resolve(tokens, v, mode) for k, v in out.items()}


def drawn_with(tokens, mode, platform=None):
    """Every name a platform can draw with in an appearance: the mapped roles, then the colours themselves."""
    out = aliases(tokens, mode, platform)
    out.update(mode_colors(tokens, mode, platform))
    return out


def platform_colors(tokens, platform, mode):
    """Only what colors.<platform> gives an appearance."""
    return {k: resolve(tokens, v, mode) for k, v in _layer((tokens.get('colors') or {}).get(platform), mode).items()}


def kit_material_roles():
    """The Material roles the kit's Android components draw with, read from the kit itself so the two cannot drift."""
    css_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'kit', 'android.css')
    try:
        found = re.findall(r'var\(--color-([a-z-]+)', open(css_path, encoding='utf-8').read())
    except OSError:
        found = list(MD_BASELINE)
    return [r for r in MD_BASELINE if r in set(found)]


def apple_palette():
    """The default values of the 42 roles: {'ios' | 'iosSheet' | 'macos': {mode: {role: colour}}}."""
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'data', 'apple-palette.json')
    return json.load(open(path, encoding='utf-8'))


def same_colour(a, b):
    try:
        return all(abs(x - y) < 0.006 for x, y in zip(parse_color(a), parse_color(b)))
    except (ColorError, TypeError, AttributeError):
        return False


def changed_apple_roles(tokens, platform='ios'):
    """The roles whose value differs from the default in any appearance: {role: [appearances]}. A role
    PALETTE.md does not name is not listed. None when the palette does not use these names (an older or a
    handed-over palette)."""
    if not {'label', 'label-secondary', 'grouped-background'} <= set(mode_colors(tokens, 'light')):
        return None
    palette, out = apple_palette(), {}
    for mode in MODES:
        mine = mode_colors(tokens, mode, platform)
        for role, value in dict(palette['ios'][mode], **(palette['macos'][mode] if platform == 'macos' else {})).items():
            if role in mine and not same_colour(mine[role], value):
                out.setdefault(role, []).append(mode)
    return out


def android_names(tokens, mode):
    """What Android can draw with. Apple's roles are not Material's, though `error` and `background` share the name: with
    these roles only Android's own colours and mappings count."""
    if changed_apple_roles(tokens) is None:
        return drawn_with(tokens, mode, 'android')
    own = ((tokens.get('colors') or {}).get('roles') or {}).get('android') or {}
    return dict({k: resolve(tokens, v, mode) for k, v in own.items()}, **platform_colors(tokens, 'android', mode))


def check_apple(tokens, platforms):
    """Warnings: roles that left their default value, and an accent changed only in part."""
    out = []
    for platform in [p for p in ('ios', 'macos') if p in platforms or (p == 'ios' and 'ipados' in platforms)]:
        changed = changed_apple_roles(tokens, platform)
        if changed is None:
            continue
        absent = [r for r in apple_palette()['ios']['light'] if r not in mode_colors(tokens, 'light', platform)]
        if absent:
            out.append('%s: %d of the 42 Apple roles are missing, so they are drawn with their default value: %s' % (platform, len(absent), ', '.join(absent)))
        others = [r for r in changed if not r.startswith('accent')]
        if others:
            out.append('%s: these roles left their default value; record the person\'s decision, or put them back: %s' % (platform, ', '.join(others)))
        if 'accent' in changed:
            part = [m for m in MODES if m not in changed['accent']]
            if part:
                out.append('%s: `accent` still has the system\'s blue in %s: bring the product\'s accent there too' % (platform, ', '.join(part)))
            if len(changed.get('accent-background', [])) < len(changed['accent']):
                out.append('%s: `accent` changed and `accent-background` did not follow: it is the accent at 12 %% in light and 24 %% in dark' % platform)
    return out


def _lstar(c):
    """CIE L* of a colour: what Material calls its tone."""
    y = luminance(c)
    return 116 * y ** (1 / 3) - 16 if y > 216 / 24389 else y * 24389 / 27


def _to_oklch(c):
    r, g, b = [(v / 255 / 12.92 if v / 255 <= 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4) for v in c[:3]]
    l_, m_, s_ = [x ** (1 / 3) for x in (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b,
                                         0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b,
                                         0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b)]
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    bb = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360


def _from_oklch(L, C, h):
    a, bb = C * math.cos(math.radians(h)), C * math.sin(math.radians(h))
    l_, m_, s_ = L + 0.3963377774 * a + 0.2158037573 * bb, L - 0.1055613458 * a - 0.0638541728 * bb, L - 0.0894841775 * a - 1.2914855480 * bb
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    lin = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
           -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)
    return [(12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055) * 255 if v > 0 else v * 12.92 * 255 for v in lin]


def tone(hue, chroma, target):
    """The colour of a hue at a tone (CIE L*, 0 to 100), with as much of the chroma as sRGB can show there."""
    if target <= 0.5:
        return (0.0, 0.0, 0.0)
    if target >= 99.5:
        return (255.0, 255.0, 255.0)
    lo, hi, best = 0.0, 1.0, (0.0, 0.0, 0.0)
    for _ in range(26):
        L = (lo + hi) / 2
        c_lo, c_hi = 0.0, chroma
        for _ in range(18):
            c = (c_lo + c_hi) / 2
            if all(-0.5 <= v <= 255.5 for v in _from_oklch(L, c, hue)):
                c_lo = c
            else:
                c_hi = c
        rgb = _from_oklch(L, chroma if all(-0.5 <= v <= 255.5 for v in _from_oklch(L, chroma, hue)) else c_lo, hue)
        best = tuple(min(255.0, max(0.0, v)) for v in rgb)
        if _lstar(best) < target:
            lo = L
        else:
            hi = L
    return best


def roles(path, seed=None, everything=False):
    """Print the Material roles PALETTE.md does not define, derived from the product's primary, as YAML to paste."""
    try:
        tokens, _, _ = load(path)
    except (ValueError, OSError) as e:
        print('ERROR  %s' % e)
        return 1
    have = {mode: android_names(tokens, mode) for mode in ('light', 'dark')}
    try:
        source = parse_color(seed or have['light'].get('primary') or drawn_with(tokens, 'light').get('primary'))
    except (ColorError, TypeError, AttributeError):
        print('ERROR  no seed: give --seed "#RRGGBB" or define colors.light.primary')
        return 1
    _, chroma, hue = _to_oklch(source)
    out = {'light': [], 'dark': []}
    derived = {'light': {}, 'dark': {}}
    for role, (palette, light, dark) in MD_BASELINE.items():
        for mode, baseline in (('light', light), ('dark', dark)):
            if role in have[mode] and not everything:
                continue
            if palette == 'E' and chroma > .08 and abs((hue - _to_oklch(parse_color('#B3261E'))[2] + 180) % 360 - 180) < 25:
                value = to_hex(tone(350, _to_oklch(parse_color(baseline))[1], round(_lstar(parse_color(baseline)))))
            elif palette in ('E', '-'):
                value = baseline
            elif role == 'surface-tint':
                value = derived[mode].get('primary') or (have[mode].get('primary') if not seed else None) or to_hex(tone(hue, chroma * PALETTE_CHROMA[palette], round(_lstar(parse_color(baseline)))))
            else:
                value = to_hex(tone((hue + 60) % 360 if palette == 'T' else hue, chroma * PALETTE_CHROMA[palette], round(_lstar(parse_color(baseline)))))
            derived[mode][role] = value
            out[mode].append((role, value))
    if not out['light'] and not out['dark']:
        print('# Every Material role is already defined in PALETTE.md: nothing to add.')
        return 0
    print('  # Paste under `colors:` in PALETTE.md, merging with an `android:` section that is already there. Derived from %s by' % to_hex(source))
    print('  # tokens.py roles: each role has the tone (CIE L*) Material\'s baseline scheme gives it and the seed\'s hue; chroma is')
    print('  # an approximation of Material\'s tonal palettes, not their algorithm. Roles PALETTE.md already defines are kept as they are.')
    print('  android:')
    for mode in ('light', 'dark'):
        print('    %s:' % mode)
        for role, value in out[mode]:
            print('      %s: "%s"' % (role, value))
    return 0


def modes_present(tokens):
    colors = tokens.get('colors') or {}
    return [m for m in MODES if isinstance(colors.get(m), dict)] or ['light']


def measure(tokens):
    """Every component with textColor and backgroundColor, in every mode: its pairs, then (name, mode, ratio, needed,
    text as drawn, background as drawn) with translucent layers composited; the ratio is None when a colour cannot be read."""
    pairs = [(n, c) for n, c in (tokens.get('components') or {}).items()
             if isinstance(c, dict) and 'textColor' in c and 'backgroundColor' in c]
    rows = []
    for mode in modes_present(tokens):
        cols = mode_colors(tokens, mode)
        base = cols.get('background') or cols.get('surface') or ('#FFFFFF' if mode.startswith('light') else '#000000')
        for name, comp in pairs:
            need = float(comp.get('minContrast', 4.5))
            try:
                fg, bg = resolve(tokens, comp['textColor'], mode), resolve(tokens, comp['backgroundColor'], mode)
                stack = [fg, bg]
                if parse_color(bg)[3] < 1:
                    stack.append(resolve(tokens, comp['over'], mode) if 'over' in comp else base)
                f, b = flatten(stack + ([base] if parse_color(stack[-1])[3] < 1 else []))
            except (ColorError, TypeError, AttributeError):
                rows.append((name, mode, None, need, None, None))
                continue
            rows.append((name, mode, ratio(f, b), need, f, b))
    return pairs, rows


def check(path, platforms=None):
    errors, warnings, rows = [], [], []
    try:
        tokens, body, headings = load(path)
    except (ValueError, OSError) as e:
        print('ERROR  %s' % e)
        return 1
    if not tokens.get('name'):
        errors.append('`name` is missing')
    colors = tokens.get('colors') or {}
    light, dark = colors.get('light'), colors.get('dark')
    if not isinstance(light, dict) or not isinstance(dark, dict):
        errors.append('`colors.light` and `colors.dark` are both required: light and dark are designed together')
    else:
        for name in sorted(set(light) ^ set(dark)):
            errors.append('colour `%s` exists in only one of colors.light and colors.dark' % name)
    for platform in PLATFORM_SECTIONS:
        section = colors.get(platform)
        if section is None:
            continue
        if not isinstance(section, dict) or not isinstance(section.get('light'), dict) or not isinstance(section.get('dark'), dict):
            errors.append('`colors.%s` needs `light` and `dark`, like `colors` itself' % platform)
            continue
        for name in sorted(set(section['light']) ^ set(section['dark'])):
            errors.append('colour `%s` exists in only one of colors.%s.light and colors.%s.dark' % (name, platform, platform))
    for mode in modes_present(tokens):
        if 'primary' not in drawn_with(tokens, mode):
            errors.append('`primary` is not defined for %s: name a colour `primary`, or map it onto one of yours in colors.roles' % mode)
    for role in sorted(set(aliases(tokens, 'light')) & set(mode_colors(tokens, 'light'))):
        errors.append('`%s` is both a colour and a mapping in colors.roles: keep one' % role)
    if 'android' in (platforms or []):
        missing = [r for r in kit_material_roles() if r not in android_names(tokens, 'light')]
        if missing:
            errors.append('Android is in play and %d Material roles the kit draws with are neither defined nor mapped, so they would be drawn in '
                          'Material\'s baseline purple: %s. The person decides how: map them onto the shared colours in colors.roles (one palette), '
                          'or give Android its own with `tokens.py roles` (it derives them from the primary), or define them' % (len(missing), ', '.join(missing)))
    for path_, value in flat(colors, 'colors.').items():
        v = resolve(tokens, value)
        try:
            parse_color(v)
        except (ColorError, TypeError, AttributeError):
            errors.append('%s: %r is not a colour this skill can read' % (path_, value))
    for path_, value in flat({k: v for k, v in tokens.items() if isinstance(v, dict)}).items():
        if isinstance(value, str) and '{' in value and resolve(tokens, value) is None:
            errors.append('%s: the reference %s points at nothing' % (path_, value))
    errors += safety_errors(tokens)
    if not errors:
        warnings += check_apple(tokens, platforms or [])
    for group in ('rounded', 'spacing'):
        for path_, value in flat(tokens.get(group) or {}, group + '.').items():
            if isinstance(value, str) and not re.fullmatch(r'-?\d+(\.\d+)?(px|em|rem)', value):
                warnings.append('%s: %r is not a px, em or rem length' % (path_, value))
    for path_, value in flat(tokens.get('typography') or {}, 'typography.').items():
        if path_.endswith('.fontSize') and not re.fullmatch(r'\d+(\.\d+)?(px|em|rem)', str(value)):
            errors.append('%s: %r is not a px, em or rem length' % (path_, value))
    for name, m in (tokens.get('motion') or {}).items():
        if not isinstance(m, dict) or not re.fullmatch(r'\d+ms', str(m.get('duration', ''))):
            errors.append('motion.%s: `duration` must be a number of ms' % name)
    known = [ALIASES.get(h, h) for h in headings]
    order = [SECTIONS.index(h) for h in known if h in SECTIONS]
    if order != sorted(order):
        warnings.append('the sections are out of the format\'s order: ' + ', '.join(SECTIONS))
    for h in set(known):
        if known.count(h) > 1:
            errors.append('the section "%s" appears twice' % h)

    for mode in ('light', 'dark'):
        for where in (tokens.get('colors') or {}, (tokens.get('colors') or {}).get('android') or {}, tokens.get('android') or {}):
            group = where.get(mode) if isinstance(where, dict) else None
            if isinstance(group, dict) and group.get('error') and str(group.get('error')).lower() in (str(group.get('primary')).lower(), str(group.get('accent')).lower()):
                warnings.append('%s: `error` is the same colour as the brand (%s): nobody can tell an error from the product; choose another red' % (mode, group['error']))
    pairs, measured = measure(tokens)
    if not pairs:
        warnings.append('no component has both textColor and backgroundColor: no contrast was measured')
    for name, mode, r, need, f, b in measured:
        if r is None:
            errors.append('components.%s: its colours cannot be read in %s' % (name, mode))
            continue
        rows.append((name, mode, r, need, to_hex(f), to_hex(b)))
        if r < need:
            s = suggest(f, b, need)
            errors.append('contrast %-9s components.%s: %.2f : 1, needs %.1f (%s on %s; try %s)' % (
                mode, name, r, need, to_hex(f), to_hex(b), ' or '.join(x for x in (s['darker'], s['lighter']) if x) or 'another pair'))
    for name, mode, r, need, f, b in rows:
        print('%-5s %-9s %-28s %6.2f : 1  needs %.1f  %s on %s' % ('ok' if r >= need else 'FAIL', mode, name, r, need, f, b))
    for w in warnings:
        print('WARN   ' + w)
    for e in errors:
        print('ERROR  ' + e)
    print('%d pairs measured, %d errors, %d warnings' % (len(rows), len(errors), len(warnings)))
    return 1 if errors else 0


def kebab(path):
    return re.sub(r'[^a-zA-Z0-9]+', '-', path).strip('-').lower()


def sheet_colors(tokens, mode):
    """iOS draws a grouped background lighter inside a sheet in Dark Mode; a role the product changed keeps its value."""
    changed = changed_apple_roles(tokens)
    if changed is None:
        return []
    return [('color-%s-sheet' % role, value) for role, value in apple_palette()['iosSheet'].get(mode, {}).items() if role not in changed]


def css(tokens):
    refuse_unsafe(tokens)

    def block(selector, pairs):
        return '%s {\n%s\n}\n' % (selector, '\n'.join('  --%s: %s;' % kv for kv in pairs))
    shared = []
    for group, prefix in (('rounded', 'rounded'), ('spacing', 'space')):
        shared += [('%s-%s' % (prefix, kebab(k)), v) for k, v in flat(tokens.get(group) or {}).items()]
    for name, m in (tokens.get('motion') or {}).items():
        if isinstance(m, dict):
            shared += [('motion-%s-duration' % kebab(name), m.get('duration', '0ms')), ('motion-%s-delay' % kebab(name), m.get('delay', '0ms')),
                       ('motion-%s-easing' % kebab(name), m.get('timingFunction', 'ease'))]
    typo = tokens.get('typography') or {}

    def type_pairs(styles, platform=None):
        out = []
        for name, style in styles.items():
            if not isinstance(style, dict) or 'fontSize' not in style:
                continue
            key = 'type-%s' % kebab(name)
            for prop, suffix in (('fontFamily', 'family'), ('fontSize', 'size'), ('fontWeight', 'weight'), ('lineHeight', 'line'),
                                 ('letterSpacing', 'tracking'), ('fontFeature', 'feature'), ('fontVariation', 'variation')):
                if prop in style:
                    out.append(('%s-%s' % (key, suffix), style[prop]))
        return out
    shared += type_pairs({k: v for k, v in typo.items() if isinstance(v, dict) and 'fontSize' in v})
    out = ['/* Generated by native-app-designer tokens.py from PALETTE.md. Do not edit: change PALETTE.md and generate again. */\n']
    modes = modes_present(tokens)
    first = modes[0]
    def named(mode, platform=None):
        """The colours of a block, then the mapped roles that are not colours themselves."""
        own = platform_colors(tokens, platform, mode) if platform else mode_colors(tokens, mode)
        section = (tokens.get('colors') or {}).get('roles') or {}
        mapped = aliases(tokens, mode, platform) if not platform else {k: v for k, v in aliases(tokens, mode, platform).items() if k in (section.get(platform) or {})}
        return [('color-' + kebab(k), v) for k, v in own.items()] + [('color-' + kebab(k), v) for k, v in mapped.items() if k not in own]
    out.append(block(':root', named(first) + shared))
    for platform in PLATFORM_SECTIONS:
        if isinstance(typo.get(platform), dict):
            out.append(block('[data-platform="%s"]' % platform, type_pairs(typo[platform])))
    for mode in modes[1:]:
        base, hc = (mode[:-3], True) if mode.endswith('-hc') else (mode, False)
        selector = '[data-appearance="%s"]' % base + ('[data-contrast="increased"]' if hc else '')
        out.append(block(selector, named(mode)))
    for platform in PLATFORM_SECTIONS:
        for mode in modes:
            pairs = named(mode, platform)
            if platform == 'ios':
                pairs += sheet_colors(tokens, mode)
            if not pairs:
                continue
            base, hc = (mode[:-3], True) if mode.endswith('-hc') else (mode, False)
            suffix = '' if mode == first else '[data-appearance="%s"]' % base + ('[data-contrast="increased"]' if hc else '')
            out.append(block(', '.join('[data-platform="%s"]%s' % (p, suffix) for p in PLATFORM_SELECTOR[platform]), pairs))
    return '\n'.join(out)


def camel(name, upper=False):
    parts = [p for p in re.split(r'[^a-zA-Z0-9]+', name) if p]
    s = ''.join(p[:1].upper() + p[1:] for p in parts)
    s = s if upper else s[:1].lower() + s[1:]
    return ('_' + s) if s[:1].isdigit() else s


def px(value):
    m = re.fullmatch(r'(-?\d+(?:\.\d+)?)px', str(value))
    return float(m.group(1)) if m else None


def fmt(n):
    return ('%g' % n)


def swift_animation(m):
    ms = re.fullmatch(r'(\d+)ms', str(m.get('duration', '0ms')).strip())
    if not ms:
        raise ValueError('motion duration %r is not a number of ms' % m.get('duration'))
    seconds = int(ms.group(1)) / 1000.0
    fn = str(m.get('timingFunction', 'ease')).strip()
    bez = bezier(fn)
    if bez:
        return '.timingCurve(%s, duration: %s)' % (', '.join(fmt(p) for p in bez), fmt(seconds))
    name = {'linear': 'linear', 'ease-in': 'easeIn', 'ease-out': 'easeOut', 'ease-in-out': 'easeInOut', 'ease': 'easeInOut'}.get(fn, 'easeInOut')
    return '.%s(duration: %s)' % (name, fmt(seconds))


def colorset(values):
    """values: {mode: css colour}. An asset catalogue colour set with any, dark and high-contrast appearances."""
    entries = []
    for mode in MODES:
        if mode not in values:
            continue
        r, g, b, a = parse_color(values[mode])
        entry = {'idiom': 'universal', 'color': {'color-space': 'srgb', 'components': {
            'red': '%.4f' % (r / 255), 'green': '%.4f' % (g / 255), 'blue': '%.4f' % (b / 255), 'alpha': '%.4f' % a}}}
        appearances = []
        if mode.startswith('dark'):
            appearances.append({'appearance': 'luminosity', 'value': 'dark'})
        if mode.endswith('-hc'):
            appearances.append({'appearance': 'contrast', 'value': 'high'})
        if appearances:
            entry['appearances'] = appearances
        entries.append(entry)
    return {'colors': entries, 'info': {'author': 'xcode', 'version': 1}}


def swift(tokens, out, prefix, platform='ios'):
    refuse_unsafe(tokens)
    if platform not in ('ios', 'macos', 'tvos', 'watchos'):
        raise ValueError('--platform %r: Swift output supports ios, macos, tvos or watchos' % platform)
    if not re.fullmatch(r'[A-Z][A-Za-z0-9]{0,40}', prefix):
        raise ValueError('--prefix %r: a Swift type prefix is letters and digits, capital first' % prefix)
    modes = modes_present(tokens)
    by_mode = {m: drawn_with(tokens, m, platform) for m in modes}
    if platform == 'watchos':
        modes = [m for m in ('light', 'light-hc') if m.replace('light', 'dark') in by_mode]
        by_mode = {m: by_mode[m.replace('light', 'dark')] for m in modes}
    names = sorted(set().union(*[set(by_mode[m]) for m in modes]))
    changed = changed_apple_roles(tokens, platform)
    system = []
    if changed is not None:
        system = [n for n in names if n in apple_palette()['ios']['light'] and n not in changed]
        targets = {k: re.sub(r'^\{colors\.light\.(.+)\}$', r'\1', str(v)) for k, v in ((tokens.get('colors') or {}).get('roles') or {}).items() if not isinstance(v, dict)}
        names = [n for n in names if n not in system and targets.get(n) not in system]
    catalog = os.path.join(out, 'DesignTokens.xcassets')
    write_inside(out, os.path.join(catalog, 'Contents.json'), json.dumps({'info': {'author': 'xcode', 'version': 1}}, indent=2))
    lines = ['// Generated by native-app-designer tokens.py from PALETTE.md. Do not edit: change PALETTE.md and generate again.',
             'import SwiftUI', '', 'enum %sTokens {' % prefix, '    enum Colors {']
    if system:
        lines += ['        // %d roles keep the system\'s value and are not copied here: use the system\'s semantic colors.' % len(system)]
    for name in names:
        values = {m: by_mode[m][name] for m in modes if name in by_mode[m]}
        asset = prefix + camel(name, True)
        folder = os.path.join(catalog, asset + '.colorset')
        write_inside(out, os.path.join(folder, 'Contents.json'), json.dumps(colorset(values), indent=2))
        lines.append('        static let %s = Color("%s")' % (camel(name), asset))
    lines += ['    }', '']
    for group, title in (('rounded', 'Radius'), ('spacing', 'Spacing')):
        values = [(k, px(v)) for k, v in flat(tokens.get(group) or {}).items() if px(v) is not None]
        if values:
            lines.append('    enum %s {' % title)
            lines += ['        static let %s: CGFloat = %s' % (camel(k), fmt(v)) for k, v in values]
            lines += ['    }', '']
    motion = [(k, v) for k, v in (tokens.get('motion') or {}).items() if isinstance(v, dict)]
    if motion:
        lines.append('    /// Durations and curves from PALETTE.md. Under Reduce Motion, replace movement with a fade or no animation.')
        lines.append('    enum Motion {')
        lines += ['        static let %s: Animation = %s' % (camel(k), swift_animation(v)) for k, v in motion]
        lines += ['    }', '']
    typo = tokens.get('typography') or {}
    styles = dict({k: v for k, v in typo.items() if isinstance(v, dict) and 'fontSize' in v})
    for platform in ('ios', 'macos', 'tvos', 'watchos'):
        if isinstance(typo.get(platform), dict):
            styles.update({'%s-%s' % (platform, k): v for k, v in typo[platform].items() if isinstance(v, dict)})
    if styles:
        lines.append('    /// Sizes at the default text size, for reference. In views use the system text styles the design names')
        lines.append('    /// (.body, .headline, ...) so Dynamic Type applies; a fixed size here never scales.')
        lines.append('    enum TypeSize {')
        lines += ['        static let %s: CGFloat = %s' % (camel(k), fmt(px(v.get('fontSize')))) for k, v in styles.items() if px(v.get('fontSize')) is not None]
        lines += ['    }', '']
    lines.append('}')
    write_inside(out, os.path.join(out, prefix + 'Tokens.swift'), '\n'.join(lines) + '\n')
    print('wrote %s and %d colour sets in %s' % (prefix + 'Tokens.swift', len(names), catalog))


def kotlin_color(value):
    r, g, b, a = parse_color(value)
    return 'Color(0x%02X%02X%02X%02X)' % tuple(int(round(v)) for v in (a * 255, r, g, b))


def compose(tokens, out, package, motion_scheme='expressive'):
    refuse_unsafe(tokens)
    if motion_scheme not in ('expressive', 'standard'):
        raise ValueError('--motion %r: Compose MotionScheme is expressive or standard' % motion_scheme)
    if not re.fullmatch(r'[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*', package):
        raise ValueError('--package %r is not a Kotlin package name' % package)
    head = '// Generated by native-app-designer tokens.py from PALETTE.md. Do not edit: change PALETTE.md and generate again.\npackage %s\n\n' % package
    modes = [m for m in modes_present(tokens) if not m.endswith('-hc')]
    color_lines, schemes = [head + 'import androidx.compose.ui.graphics.Color\n'], {}
    for mode in modes:
        cols = drawn_with(tokens, mode, 'android')
        for name, value in cols.items():
            color_lines.append('val %s%s = %s' % (camel(mode, True), camel(name, True), kotlin_color(value)))
        schemes[mode] = [r for r in M3_ROLES if r in cols]
        color_lines.append('')
    write_inside(out, os.path.join(out, 'Color.kt'), '\n'.join(color_lines) + '\n')

    rounded = {k: px(v) for k, v in flat(tokens.get('rounded') or {}).items() if px(v) is not None}
    shape = [head + 'import androidx.compose.foundation.shape.RoundedCornerShape\nimport androidx.compose.material3.Shapes\nimport androidx.compose.ui.unit.dp\n']
    args = ['    %s = RoundedCornerShape(%s.dp),' % (camel(k), fmt(rounded[k])) for k in M3_SHAPES if k in rounded]
    shape.append('val AppShapes = Shapes(\n%s\n)\n' % '\n'.join(args) if args else 'val AppShapes = Shapes()\n')
    extra = [k for k in rounded if k not in M3_SHAPES]
    if extra:
        shape.append('// Corners that are not one of Material\'s five shape sizes.\nobject AppCorners {')
        shape += ['    val %s = %s.dp' % (camel(k), fmt(rounded[k])) for k in extra]
        shape.append('}')
    write_inside(out, os.path.join(out, 'Shape.kt'), '\n'.join(shape) + '\n')

    typo = tokens.get('typography') or {}
    styles = {k: v for k, v in typo.items() if isinstance(v, dict) and 'fontSize' in v}
    styles.update({k: v for k, v in (typo.get('android') or {}).items() if isinstance(v, dict)})
    tlines = [head + 'import androidx.compose.material3.Typography\nimport androidx.compose.ui.text.TextStyle\nimport androidx.compose.ui.text.font.FontWeight\nimport androidx.compose.ui.unit.sp\n']
    targs = []
    for role in M3_TYPE:
        s = styles.get(role)
        if not s or px(s.get('fontSize')) is None:
            continue
        parts = ['fontSize = %s.sp' % fmt(px(s['fontSize']))]
        if px(s.get('lineHeight')) is not None:
            parts.append('lineHeight = %s.sp' % fmt(px(s['lineHeight'])))
        if 'fontWeight' in s:
            parts.append('fontWeight = FontWeight(%d)' % weight(s['fontWeight']))
        if px(s.get('letterSpacing')) is not None:
            parts.append('letterSpacing = %s.sp' % fmt(px(s['letterSpacing'])))
        targs.append('    %s = TextStyle(%s),' % (camel(role), ', '.join(parts)))
    tlines.append('// Only the styles PALETTE.md names (typography.android or flat) replace Material\'s; the rest keep its defaults.')
    tlines.append('val AppTypography = Typography(\n%s\n)\n' % '\n'.join(targs) if targs else 'val AppTypography = Typography()\n')
    write_inside(out, os.path.join(out, 'Type.kt'), '\n'.join(tlines) + '\n')

    theme = [head + 'import androidx.compose.foundation.isSystemInDarkTheme\n'
             'import androidx.compose.material3.MaterialExpressiveTheme\nimport androidx.compose.material3.MotionScheme\n'
             'import androidx.compose.material3.darkColorScheme\nimport androidx.compose.material3.expressiveLightColorScheme\nimport androidx.compose.runtime.Composable\n']
    for mode in modes:
        fn = 'expressiveLightColorScheme' if mode == 'light' else 'darkColorScheme'
        rows = ['    %s = %s%s,' % (camel(r), camel(mode, True), camel(r, True)) for r in schemes[mode]]
        theme.append('private val %sScheme = %s(\n%s\n)\n' % (camel(mode, True), fn, '\n'.join(rows)))
    missing = [r for r in ('primary', 'on-primary', 'surface', 'on-surface', 'error') if r not in schemes.get('light', [])]
    if missing:
        theme.append('// PALETTE.md does not name these Material roles, so the baseline values apply: %s.\n' % ', '.join(missing))
    dark = 'DarkScheme' if 'dark' in modes else 'LightScheme'
    theme.append('// MaterialExpressiveTheme and MotionScheme are stable in Compose Material3 1.5.0.\n@Composable\nfun AppTheme(darkTheme: Boolean = isSystemInDarkTheme(), content: @Composable () -> Unit) {\n'
                 '    MaterialExpressiveTheme(\n        colorScheme = if (darkTheme) %s else LightScheme,\n        motionScheme = MotionScheme.%s(),\n'
                 '        shapes = AppShapes,\n        typography = AppTypography,\n        content = content,\n    )\n}' % (dark, motion_scheme))
    write_inside(out, os.path.join(out, 'Theme.kt'), '\n'.join(theme) + '\n')
    left = [r for r in M3_ROLES if r not in schemes.get('light', [])]
    print('wrote Color.kt, Shape.kt, Type.kt and Theme.kt in %s (%d Material roles mapped)' % (out, len(schemes.get('light', []))))
    if left:
        print('NOTE  %d Material roles are not in PALETTE.md and keep Material\'s baseline (purple) values: %s. `tokens.py roles PALETTE.md` derives them.' % (len(left), ', '.join(left)))


def option(argv, flag, default=None):
    return argv[argv.index(flag) + 1] if flag in argv and argv.index(flag) + 1 < len(argv) else default


def main(argv):
    if len(argv) < 2 or argv[0] not in ('check', 'roles', 'css', 'swift', 'compose', 'json'):
        print(__doc__)
        return 0 if argv[:1] in (['-h'], ['--help']) else 2
    command, path = argv[0], argv[1]
    if command == 'check':
        return check(path, [p for p in (option(argv, '--platforms') or '').split(',') if p])
    if command == 'roles':
        return roles(path, option(argv, '--seed'), '--all' in argv)
    try:
        tokens, _, _ = load(path)
    except (ValueError, OSError) as e:
        print('ERROR  %s' % e)
        return 1
    out = option(argv, '-o')
    if command == 'json':
        print(json.dumps(tokens, indent=2, ensure_ascii=False))
    elif command == 'css':
        text = css(tokens)
        if out:
            write_inside(os.path.dirname(os.path.abspath(out)), out, text)
            print('wrote %s' % out)
        else:
            print(text)
    elif not out:
        print('%s needs -o DIR' % command)
        return 2
    elif command == 'swift':
        swift(tokens, out, option(argv, '--prefix', 'Design'), option(argv, '--platform', 'ios'))
    else:
        compose(tokens, out, option(argv, '--package', 'com.example.ui.theme'), option(argv, '--motion', 'expressive'))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, ColorError, OSError, RecursionError, OverflowError) as e:
        print('ERROR  %s' % e)
        sys.exit(1)
