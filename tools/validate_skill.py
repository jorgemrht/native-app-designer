#!/usr/bin/env python3
"""Check that a skill folder follows the Agent Skills format and carries nothing it should not. Standard library only.

  python3 tools/validate_skill.py skills/native-app-designer

Three layers, all static: nothing in the skill is trusted, and its scripts are only asked for --help.
  format    the frontmatter's fields, the name, the description, the body's length, references linked one level deep
  scripts   a docstring, --help, no prompt, standard library only
  safety    network use, running other programs, deleting files, writes that could follow a link, invisible or
            bidirectional characters, encoded blobs, comments in Markdown and HTML, the hosts every link points
            at, symbolic links, e-mail addresses, home paths

FAIL is a rule broken. WARN is something a person must read and judge. INFO is a count worth knowing.
Exit status 1 when anything fails. It does not judge whether the skill behaves well: the evaluations do that.
"""
import ast
import os
import re
import subprocess
import sys
import unicodedata

ALLOWED_KEYS = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
ALLOWED_FOLDERS = ('references', 'scripts', 'assets', 'evals', 'agents')
STDLIB = {'argparse', 'colorsys', 'contextlib', 'datetime', 'html', 'io', 'json', 'math', 'os', 'pathlib', 'plistlib', 're',
          'shutil', 'subprocess', 'sys', 'textwrap', 'unicodedata', 'collections', 'itertools', 'functools', 'copy', 'ast'}
TEXT = ('.md', '.py', '.js', '.mjs', '.css', '.html', '.json', '.txt', '.yaml', '.yml', '.swift', '.xcstrings', '.entitlements', '.pbxproj')
PATTERNS = [
    ('FAIL', 'network-python', ('.py',), r'\b(?:urllib|http\.client|socket|requests|ftplib|smtplib|httpx|aiohttp)\b'),
    ('FAIL', 'network-javascript', ('.js', '.html'), r'\bfetch\s*\(|XMLHttpRequest|WebSocket|sendBeacon|EventSource|\bimport\s*\('),
    ('FAIL', 'remote-host', ('.mjs',), r'(?:https?|wss?)://(?!127\.0\.0\.1|localhost|x\b)|\bimport\s*\(|from\s+["\'](?!node:)'),
    ('WARN', 'local-connection', ('.mjs',), r'\bfetch\s*\(|WebSocket'),
    ('FAIL', 'remote-resource', ('.js', '.html', '.css'), r'(?:src|href)\s*=\s*["\'](?:https?:)?//|url\(\s*["\']?(?:https?:)?//|@import\s+["\']?(?:https?:)?//'),
    ('FAIL', 'unguarded-write', ('.py',), r'\bopen\([^)\n]*,\s*["\'][wax]b?\+?["\']|shutil\.(?:copy\w*|move)\('),
    ('FAIL', 'prompts-the-person', ('.py',), r'\binput\s*\(|getpass'),
    ('FAIL', 'home-path', TEXT, r'/Users/[A-Za-z]|/home/[a-z]'),
    ('FAIL', 'mentions-a-simulator', TEXT, r'(?i)simulador|\bsimulator|simctl|emulador|\bemulator'),
    ('FAIL', 'tells-a-source', TEXT, r'(?i)developer\.apple\.com/(?:design|documentation|videos|news)|m3\.material\.io|developer\.android\.com|\bHIG\b|human interface guidelines|\bWWDC|"fetched"|\bdistilled\b|\b[CA]AQ\d?:|\basrg\b|guidelines digest|screenshot compared|seen in a screenshot|\bas measured\b|\.ds[A-Z][a-z]+|in (?:apple|google)\'s tests'),
    ('WARN', 'runs-other-programs', ('.py',), r'\beval\s*\(|\bexec\s*\(|os\.system|subprocess\.|\bpickle\b|__import__'),
    ('WARN', 'deletes-files', ('.py',), r'os\.remove|os\.unlink|shutil\.rmtree|os\.rmdir'),
    ('WARN', 'dynamic-javascript', ('.js', '.mjs', '.html'), r'\beval\s*\(|new Function\b|document\.write\b|document\.cookie|localStorage|sessionStorage'),
    ('WARN', 'encoded-blob', TEXT, r'[A-Za-z0-9+/=]{200,}'),
    ('WARN', 'e-mail-address', TEXT, r'[\w.+-]+@[\w-]+\.[a-z]{2,}'),
]
HOSTS = {'developer.apple.com', 'developer.android.com', 'support.google.com', 'developers.google.com', 'source.android.com',
         'm3.material.io', 'github.com', 'www.w3.org', 'www.apple.com', 'example.com', 'attacker.example'}
EXPECTED_COMMENTS = {'open', 'native-app-designer 1.1.0 · layout 1'}


class Report:
    def __init__(self):
        self.lines, self.fail, self.warn = [], 0, 0

    def add(self, level, rule, detail):
        self.fail += level == 'FAIL'
        self.warn += level == 'WARN'
        self.lines.append('%-5s %-24s %s' % (level, rule, detail))


def read(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        return f.read()


def frontmatter(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m:
        return None, text
    fields = {}
    for line in m.group(1).split('\n'):
        k = re.match(r'([A-Za-z][\w-]*):\s*(.*)$', line)
        if k:
            fields[k.group(1)] = k.group(2).strip().strip('"\'')
    return fields, text[m.end():]


def links(text):
    return [l for l in re.findall(r'\]\(([^)\s#]+)(?:#[^)]*)?\)', text) if not re.match(r'[a-z]+:', l)]


def check_format(skill, r):
    path = os.path.join(skill, 'SKILL.md')
    if not os.path.exists(path):
        r.add('FAIL', 'skill-md', 'no SKILL.md')
        return
    fields, body = frontmatter(read(path))
    if fields is None:
        r.add('FAIL', 'frontmatter', 'SKILL.md does not open with a --- block')
        return
    top = set(re.findall(r'^([A-Za-z][\w-]*):', read(path).split('\n---\n')[0], re.M))
    for key in sorted(top - ALLOWED_KEYS):
        r.add('FAIL', 'frontmatter-field', '"%s" is not a field of the format (%s)' % (key, ', '.join(sorted(ALLOWED_KEYS))))
    name, folder = fields.get('name', ''), os.path.basename(os.path.abspath(skill))
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64:
        r.add('FAIL', 'name', '"%s": 1 to 64 lowercase letters, digits and single hyphens' % name)
    if name != folder:
        r.add('FAIL', 'name-folder', 'name "%s" differs from the folder "%s"' % (name, folder))
    if re.search(r'anthropic|claude', name):
        r.add('FAIL', 'name-reserved', 'the name contains a reserved word')
    d = fields.get('description', '')
    if not d or len(d) > 1024:
        r.add('FAIL', 'description-length', '%d characters (1 to 1,024)' % len(d))
    if re.search(r'[<>]', d):
        r.add('FAIL', 'description-angle', 'the description contains < or >')
    if not re.search(r'\bUse (?:when|whenever|this|it)\b', d):
        r.add('WARN', 'description-trigger', 'the description does not say when to use the skill')
    if re.match(r'(?:I |You |We )', d):
        r.add('WARN', 'description-person', 'the description is not in the third person')
    if len(fields.get('compatibility', '')) > 500:
        r.add('FAIL', 'compatibility-length', '%d characters (500 at most)' % len(fields['compatibility']))
    n = body.count('\n') + 1
    r.add('FAIL' if n >= 500 else 'INFO', 'body-length', 'SKILL.md body: %d lines, about %d words (under 500 lines); description %d characters' % (n, len(body.split()), len(d)))
    whole = len(read(path))
    r.add('FAIL' if whole > 14300 else 'INFO', 'skill-tokens', 'SKILL.md: %d characters, about %d tokens (under 5,000: 14,300 characters at 2.87 each)' % (whole, whole / 2.87))
    if '\\' in re.sub(r'`[^`]*`', '', body):
        r.add('WARN', 'backslash', 'a backslash outside code in SKILL.md: paths use forward slashes')
    linked = set()
    for l in links(body):
        if not os.path.exists(os.path.join(skill, l)):
            r.add('FAIL', 'broken-link', 'SKILL.md links to %s, which does not exist' % l)
        linked.add(os.path.normpath(l))
    refs = os.path.join(skill, 'references')
    for f in sorted(os.listdir(refs)) if os.path.isdir(refs) else []:
        full = os.path.join(refs, f)
        if os.path.isdir(full):
            r.add('FAIL', 'reference-depth', 'references/%s is a folder: references stay one level deep' % f)
            continue
        if os.path.join('references', f) not in linked and '`%s`' % f[:-3] not in body:
            r.add('FAIL', 'reference-not-indexed', 'references/%s is neither linked nor named in SKILL.md' % f)
        text = read(full)
        for l in links(text):
            if not os.path.exists(os.path.join(refs, l)):
                r.add('FAIL', 'broken-link', 'references/%s links to %s, which does not exist' % (f, l))
        lines = text.split('\n')
        if len(lines) > 100 and not any(re.match(r'#+ +(Contents|Table of contents)\b', x) for x in lines[:40]):
            r.add('WARN', 'reference-contents', 'references/%s has %d lines and no Contents section near its top' % (f, len(lines)))
    for folder_name in sorted(os.listdir(skill)):
        if os.path.isdir(os.path.join(skill, folder_name)) and folder_name not in ALLOWED_FOLDERS:
            r.add('WARN', 'folder', '"%s" is not one of %s' % (folder_name, ', '.join(ALLOWED_FOLDERS)))
    for junk in ('README.md', 'CHANGELOG.md', 'INSTALL.md'):
        if os.path.exists(os.path.join(skill, junk)):
            r.add('WARN', 'extra-document', '%s inside the skill: a skill holds what the agent needs, not documents about itself' % junk)


def check_scripts(skill, r):
    folder = os.path.join(skill, 'scripts')
    for f in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if not f.endswith('.py'):
            continue
        path, text = os.path.join(folder, f), read(os.path.join(folder, f))
        if not text.startswith('#!'):
            r.add('WARN', 'script-shebang', '%s has no #! line' % f)
        if '"""' not in '\n'.join(text.split('\n')[:3]):
            r.add('FAIL', 'script-docstring', '%s does not open with a docstring saying what it does' % f)
        try:
            tree = ast.parse(text)
        except SyntaxError as e:
            r.add('FAIL', 'script-syntax', '%s does not parse: %s' % (f, e))
            continue
        modules = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules.update(a.name.split('.')[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                modules.add(node.module.split('.')[0])
        known = STDLIB | set(getattr(sys, 'stdlib_module_names', ()))
        for module in sorted(modules):
            if module not in known and not os.path.exists(os.path.join(folder, module + '.py')):
                r.add('FAIL', 'script-dependency', '%s imports %s, which is not the standard library' % (f, module))
        if "if __name__ == '__main__'" not in text:
            r.add('WARN', 'script-no-main-guard', '%s has no main guard, so it was not run: asking it for help would do its whole work' % f)
            continue
        try:
            p = subprocess.run([sys.executable, '-I', path, '--help'], capture_output=True, text=True, timeout=20, stdin=subprocess.DEVNULL)
            if not p.stdout.strip():
                r.add('FAIL', 'script-help', '%s --help prints nothing' % f)
            elif p.returncode != 0:
                r.add('WARN', 'script-help-status', '%s --help exits %d: asking for help is not an error' % (f, p.returncode))
        except (OSError, subprocess.SubprocessError) as e:
            r.add('FAIL', 'script-help', '%s --help did not finish: %s' % (f, e))


def check_safety(skill, r):
    counts, comments, hosts = {}, {}, {}
    for folder, dirs, files in os.walk(skill):
        dirs[:] = sorted(d for d in dirs if d != '__pycache__')
        if '__pycache__' in os.listdir(folder):
            r.add('WARN', 'cache-folder', '%s/__pycache__ should not ship' % os.path.relpath(folder, skill))
        for f in sorted(files):
            path, rel = os.path.join(folder, f), os.path.relpath(os.path.join(folder, f), skill)
            if os.path.islink(path):
                r.add('FAIL', 'symbolic-link', '%s is a link: a skill ships files, not pointers to other places' % rel)
                continue
            ext = os.path.splitext(f)[1]
            counts[ext or f] = counts.get(ext or f, 0) + 1
            if ext not in TEXT:
                r.add('WARN', 'not-text', '%s is not a text file this check reads' % rel)
                continue
            text = read(path)
            for n, line in enumerate(text.split('\n'), 1):
                for ch in line:
                    code, cat = ord(ch), unicodedata.category(ch)
                    if (cat in ('Cf', 'Co', 'Cn', 'Zl', 'Zp') or (cat == 'Cc' and ch != '\t') or 0xE0000 <= code <= 0xE007F
                            or 0xFE00 <= code <= 0xFE0F or 0xE0100 <= code <= 0xE01EF):
                        r.add('FAIL', 'invisible-character', '%s:%d U+%04X %s' % (rel, n, ord(ch), unicodedata.name(ch, '?')))
            for level, rule, exts, pattern in PATTERNS:
                if ext in exts:
                    hits = [(n, m.group(0)) for n, line in enumerate(text.split('\n'), 1) for m in [re.search(pattern, line)] if m]
                    if hits:
                        shown = ', '.join('%d %s' % (n, h[:40]) for n, h in hits[:6]) + (' and %d more' % (len(hits) - 6) if len(hits) > 6 else '')
                        r.add(level, rule, '%s: %s' % (rel, shown))
            if ext in ('.md', '.html'):
                for c in re.findall(r'<!--(.*?)-->', text, re.S):
                    key = ('html: ' if ext == '.html' else '') + ' '.join(c.split())
                    comments[key] = comments.get(key, 0) + 1
            for host in re.findall(r'https?://([A-Za-z0-9.-]+)', text):
                hosts.setdefault(host.lower(), rel)
    for c, n in sorted(comments.items()):
        r.add('INFO' if c in EXPECTED_COMMENTS or c.startswith('html: ') else 'WARN', 'comment', '"%s" (×%d): invisible when rendered' % (c[:90], n))
    strangers = sorted(h for h in hosts if h not in HOSTS)
    for h in strangers:
        r.add('WARN', 'host', '%s (first in %s) is not one of the documentation hosts this skill cites' % (h, hosts[h]))
    r.add('INFO', 'hosts', ', '.join(sorted(hosts)) or 'none')
    r.add('INFO', 'files', ', '.join('%s %d' % kv for kv in sorted(counts.items())))


def main(argv):
    if len(argv) != 1 or argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0 if argv[:1] in (['-h'], ['--help']) else 2
    skill = argv[0]
    r = Report()
    check_format(skill, r)
    check_scripts(skill, r)
    check_safety(skill, r)
    order = {'FAIL': 0, 'WARN': 1, 'INFO': 2}
    for line in sorted(r.lines, key=lambda l: order[l.split()[0]]):
        print(line)
    print('\nVALIDATE: %s  (fail %d, warn %d)' % ('FAIL' if r.fail else 'PASS', r.fail, r.warn))
    print('Not checked here: whether the skill behaves as it says (the evaluations), and whether its platform facts are right.')
    return 1 if r.fail else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
