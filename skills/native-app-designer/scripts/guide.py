#!/usr/bin/env python3
"""Print only the part of this skill's references that a task needs, instead of opening whole files.

  guide.py apple-patterns                     the file's sections, with their size
  guide.py apple-patterns sign settings       the sections whose heading has one of those words, whole
  guide.py kit ios alert widget onoff         the kit's classes for those pieces (ios, macos, android, tvos, watchos)
  guide.py check misaligned no-way-out        what an audit finding means and how it is fixed
  guide.py search "undo" apple-patterns       the lines that say it, with their section (every reference if no file)

Reads only this skill's own folder and writes nothing."""
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFS = os.path.join(HERE, 'references')
KIT = {'ios': 'kit-apple', 'ipados': 'kit-apple', 'macos': 'kit-apple', 'android': 'kit-android', 'tvos': 'kit-apple', 'watchos': 'kit-apple'}


def plain(text):
    return ''.join(c for c in unicodedata.normalize('NFD', text.lower()) if unicodedata.category(c) != 'Mn')


def names():
    return sorted(f[:-3] for f in os.listdir(REFS) if f.endswith('.md'))


def load(name):
    name = os.path.basename(name).replace('.md', '')
    if name not in names():
        sys.exit('no reference "%s": %s' % (name, ', '.join(names())))
    with open(os.path.join(REFS, name + '.md'), encoding='utf-8') as f:
        return f.read()


def sections(text):
    """[(level, heading, body)], where a section's body runs to the next heading of its level or above."""
    lines, heads, fenced = text.split('\n'), [], False
    for i, line in enumerate(lines):
        fenced ^= line.startswith('```')
        m = None if fenced else re.match(r'(#{2,4}) +(.+)', line)
        if m and not m.group(2).startswith('Contents'):
            heads.append((i, len(m.group(1)), m.group(2)))
    out = []
    for k, (i, level, title) in enumerate(heads):
        end = next((j for j, l, _ in heads[k + 1:] if l <= level), len(lines))
        out.append((i, end, level, title, '\n'.join(lines[i:end]).rstrip()))
    return out


def has(words, text):
    text = re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', text) + ' ' + text
    text = plain(text)
    return any(re.search(r'(?<![a-z0-9])' + re.escape(plain(w)), text) for w in words)


def show(name, words):
    parts = sections(load(name))
    if not words:
        for _, _, level, title, body in parts:
            print('%s%s  (%.1f KB)' % ('  ' * (level - 2), title, len(body) / 1000))
        return 0
    done, last = 0, -1
    for start, end, _, title, body in parts:
        if start >= last and has(words, title):
            print(body + '\n')
            done, last = done + 1, end
    if not done:
        print('no heading of %s has %s; its lines that do:' % (name, ' or '.join(words)))
        return search(words, [name])
    missed = [w for w in words if not any(has([w], t) for _, _, _, t, _ in parts)]
    if missed:
        print('no heading has %s; the lines that do:' % ' or '.join(missed))
        search(missed, [name])
    return 0


def search(words, files):
    found = 0
    for name in files or names():
        section = ''
        for line in load(name).split('\n'):
            if line.startswith('#'):
                section = line.lstrip('# ')
            elif has(words, line):
                found += 1
                if found <= 40:
                    print('%s › %s: %s' % (name, section, line.strip()[:420]))
    if found > 40:
        print('%d more: name a file or a narrower word' % (found - 40))
    return 0 if found else 1


def kit(platform, words):
    platform = {'tv': 'tvos', 'watch': 'watchos', 'mac': 'macos', 'ipad': 'ipados', 'iphone': 'ios'}.get(platform.lower(), platform.lower())
    if platform not in KIT:
        sys.exit('platform: ' + ', '.join(sorted(KIT)))
    wanted = {'ios': 'iPhone', 'ipados': 'iPhone', 'macos': 'Mac', 'android': 'Android', 'tvos': 'Apple TV', 'watchos': 'Apple Watch'}[platform]
    done = 0
    for _, _, level, title, body in sections(load(KIT[platform])):
        if level != 2 or wanted not in title:
            continue
        for line in body.split('\n'):
            if not words or (line.startswith('|') and has(words, line.replace('.', ' ').replace('-', ' ') + ' ' + line)):
                print(line)
                done += 1
        for block in body.split('\n\n')[1:]:
            if words and not block.startswith('|') and has(words, block.replace('.', ' ').replace('-', ' ') + ' ' + block):
                print('\n' + block)
                done += 1
    if not done:
        print('nothing by that name; without words it prints the whole table')
    return 0 if done else 1


def check(ids):
    missing = []
    for one in ids:
        rows = [l for l in load('anti-patterns').split('\n') if l.startswith('|') and '`%s`' % one in l]
        print('\n'.join(rows) if rows else '', end='\n' if rows else '')
        if not rows and search([one], ['quality-review']):
            missing.append(one)
    if missing:
        print('not explained here: %s. The finding\'s own line says what it saw' % ', '.join(missing))
    return 0


def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__ + '\n\nReferences: ' + ', '.join(names()))
        return 0 if argv else 2
    if argv[0] == 'kit' and len(argv) > 1:
        return kit(argv[1], argv[2:])
    if argv[0] == 'check' and len(argv) > 1:
        return check(argv[1:])
    if argv[0] == 'search' and len(argv) > 1:
        return search([argv[1]], argv[2:])
    return show(argv[0], argv[1:])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
