#!/usr/bin/env python3
"""WCAG 2 contrast, exactly. Python 3 standard library only.

  contrast.py FOREGROUND BACKGROUND [--over SURFACE ...] [--min RATIO]
      Contrast of FOREGROUND on BACKGROUND. A translucent colour is first laid over what is behind it: BACKGROUND over
      each --over surface (outermost last), FOREGROUND over the result. Exit status 1 when the ratio is under --min.

  contrast.py --suggest FOREGROUND BACKGROUND [--over SURFACE ...] [--min RATIO]
      The nearest lighter and darker tints/shades of FOREGROUND (blended toward white/black) that reach --min on the flattened BACKGROUND.

Colours: #RGB, #RGBA, #RRGGBB, #RRGGBBAA, rgb()/rgba(), hsl()/hsla(), oklch(), transparent, black, white.
Thresholds (WCAG 2.2, which Apple's and Android's guidance both quote): 4.5 for text, 3 for large text (Apple: from 18 pt, or
bold at any size; WCAG and Android: from 24 px, or 18.66 px bold) and for the parts of a control or a graphic that carry meaning, 7 for small text in a colour of your own.
"""
import math
import re
import sys

NAMED = {'transparent': (0, 0, 0, 0.0), 'black': (0, 0, 0, 1.0), 'white': (255, 255, 255, 1.0)}


class ColorError(ValueError):
    pass


def _num(token, scale=1.0):
    token = token.strip()
    if token.endswith('%'):
        return float(token[:-1]) / 100.0 * scale
    return float(token)


def _hsl(h, s, l):
    h = (h % 360) / 360.0
    if s == 0:
        return (l * 255,) * 3
    q = l * (1 + s) if l < 0.5 else l + s - l * s
    p = 2 * l - q

    def channel(t):
        t %= 1.0
        if t < 1 / 6:
            return p + (q - p) * 6 * t
        if t < 1 / 2:
            return q
        if t < 2 / 3:
            return p + (q - p) * (2 / 3 - t) * 6
        return p
    return tuple(channel(h + d) * 255 for d in (1 / 3, 0, -1 / 3))


def _oklch(l, c, h):
    a, b = c * math.cos(math.radians(h)), c * math.sin(math.radians(h))
    l_, m_, s_ = l + 0.3963377774 * a + 0.2158037573 * b, l - 0.1055613458 * a - 0.0638541728 * b, l - 0.0894841775 * a - 1.2914855480 * b
    l3, m3, s3 = l_ ** 3, m_ ** 3, s_ ** 3
    lin = (4.0767416621 * l3 - 3.3077115913 * m3 + 0.2309699292 * s3,
           -1.2684380046 * l3 + 2.6097574011 * m3 - 0.3413193965 * s3,
           -0.0041960863 * l3 - 0.7034186147 * m3 + 1.7076147010 * s3)

    def gamma(v):
        v = min(1.0, max(0.0, v))
        return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
    return tuple(gamma(v) * 255 for v in lin)


def parse_color(text):
    """Return (r, g, b, a): channels 0 to 255 as floats, alpha 0 to 1."""
    s = str(text).strip().lower()
    if s in NAMED:
        return tuple(float(v) for v in NAMED[s][:3]) + (NAMED[s][3],)
    m = re.fullmatch(r'#([0-9a-f]{3,8})', s)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            h = ''.join(ch * 2 for ch in h)
        if len(h) not in (6, 8):
            raise ColorError('not a colour: %s' % text)
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        return (float(r), float(g), float(b), int(h[6:8], 16) / 255.0 if len(h) == 8 else 1.0)
    m = re.fullmatch(r'(rgba?|hsla?|oklch)\((.*)\)', s)
    if not m:
        raise ColorError('unsupported colour (use hex, rgb(), hsl() or oklch()): %s' % text)
    parts = [p for p in re.split(r'[\s,/]+', m.group(2).strip()) if p]
    if len(parts) not in (3, 4):
        raise ColorError('not a colour: %s' % text)
    kind = m.group(1)
    try:
        alpha = _num(parts[3]) if len(parts) == 4 else 1.0
        if kind.startswith('rgb'):
            rgb = tuple(_num(p, 255.0) for p in parts[:3])
        elif kind.startswith('hsl'):
            rgb = _hsl(float(parts[0].replace('deg', '')), _num(parts[1]) if '%' in parts[1] else float(parts[1]) / 100,
                       _num(parts[2]) if '%' in parts[2] else float(parts[2]) / 100)
        else:
            rgb = _oklch(_num(parts[0]), _num(parts[1], 0.4), float(parts[2].replace('deg', '')))
        return tuple(min(255.0, max(0.0, float(v))) for v in rgb) + (min(1.0, max(0.0, alpha)),)
    except (ValueError, OverflowError, TypeError, ZeroDivisionError):
        raise ColorError('not a colour: %s' % text)


def over(top, bottom):
    """Lay `top` over `bottom` (source-over). Both are (r, g, b, a)."""
    ta, ba = top[3], bottom[3]
    a = ta + ba * (1 - ta)
    if a == 0:
        return (0.0, 0.0, 0.0, 0.0)
    return tuple((top[i] * ta + bottom[i] * ba * (1 - ta)) / a for i in range(3)) + (a,)


def flatten(colors):
    """Composite a stack given innermost first (text, its background, the surface behind, ...). The last is taken as
    opaque. Returns (text as drawn, background as drawn), both opaque."""
    stack = [parse_color(c) if isinstance(c, str) else c for c in colors]
    base = stack[-1][:3] + (1.0,)
    for layer in reversed(stack[1:-1]):
        base = over(layer, base)
    return over(stack[0], base), base


def luminance(c):
    def lin(v):
        v /= 255.0
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(c[0]) + 0.7152 * lin(c[1]) + 0.0722 * lin(c[2])


def ratio(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def contrast(foreground, background, surfaces=()):
    """Contrast ratio of a foreground on a background, laid over optional surfaces (outermost last)."""
    fg, bg = flatten([foreground, background] + list(surfaces) if surfaces else [foreground, background])
    return ratio(fg, bg)


def to_hex(c):
    return '#%02X%02X%02X' % tuple(int(round(min(255, max(0, v)))) for v in c[:3])


def suggest(foreground, background, minimum):
    """Nearest lighter and darker versions of the foreground that reach `minimum` on the background, or None."""
    fg, bg = flatten([foreground, background])
    out = {}
    for name, target in (('lighter', (255.0, 255.0, 255.0)), ('darker', (0.0, 0.0, 0.0))):
        found = None
        for step in range(0, 1001):
            t = step / 1000.0
            mixed = tuple(fg[i] + (target[i] - fg[i]) * t for i in range(3)) + (1.0,)
            if ratio(parse_color(to_hex(mixed)), bg) >= minimum:    # measured as it will be written
                found = to_hex(mixed)
                break
        out[name] = found
    return out


def verdict(r):
    if r >= 7:
        return 'passes 7 (small text in a colour of your own), 4.5 and 3'
    if r >= 4.5:
        return 'passes 4.5 (text) and 3; fails 7'
    if r >= 3:
        return 'passes 3 (large text, meaningful parts of controls and graphics); fails 4.5 for text'
    return 'fails 3, 4.5 and 7'


def main(argv):
    args, surfaces, minimum, want_suggest = [], [], None, False
    it = iter(argv)
    for a in it:
        if a == '--over':
            surfaces.append(next(it, None))
        elif a == '--min':
            minimum = float(next(it, '4.5'))
        elif a == '--suggest':
            want_suggest = True
        elif a in ('-h', '--help'):
            print(__doc__)
            return 0
        else:
            args.append(a)
    if len(args) != 2 or None in surfaces:
        print(__doc__)
        return 2
    try:
        fg, bg = flatten([args[0], args[1]] + surfaces if surfaces else [args[0], args[1]])
    except ColorError as e:
        print('error: %s' % e)
        return 2
    r = ratio(fg, bg)
    print('%.2f : 1   %s on %s   %s' % (r, to_hex(fg), to_hex(bg), verdict(r)))
    if want_suggest:
        s = suggest(fg, bg, minimum or 4.5)
        print('to reach %.1f: lighter %s, darker %s' % (minimum or 4.5, s['lighter'] or 'none', s['darker'] or 'none'))
    return 1 if minimum is not None and r < minimum else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
