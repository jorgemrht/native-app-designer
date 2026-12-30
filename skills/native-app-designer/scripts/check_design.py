#!/usr/bin/env python3
"""Check a product's design package without a browser. Standard library only; never asks anything.

  check_design.py PROJECT_DIR [--folder docs/design] [--json]
  check_design.py PROJECT_DIR --write-notes    write SCREENS.md, COMPONENTS.md and design.spec.json (machine-readable
                                               contract for coding agents) from design.html and PALETTE.md
  check_design.py PROJECT_DIR --inventory      print what COMPONENTS.md holds

It reads the product's folder in the project — docs/design by default (falling back to native-app-designer if present,
or the folder named by --folder) — and reports findings by severity: P0 blocks a task, P1 must be fixed before the design
is shown, P2 should be fixed, P3 is polish. Exit status 1 when a P0 or P1 remains,
except while the folder only waits for the person's answers (CHECK: WAITING).

What it cannot see, it says: overlap, cut text, touch-target sizes and contrast as drawn need the page's own audit in a
browser (the "Run the audit" button, or pd.audit() from the console). A check that did not run is never a pass.
"""
import json
import os
import re
import sys
from html.parser import HTMLParser

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MAX_BYTES = 5_000_000
LAYOUT = 1


def _load_known_icons():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'kit', 'icons.js')
    if not os.path.isfile(p):
        return set()
    try:
        txt = open(p, encoding='utf-8').read()
        return set(re.findall(r"^\s*'?([a-z0-9-]+)'?\s*:\s*\[", txt, re.M))
    except OSError:
        return set()


KNOWN_ICONS = _load_known_icons()


def read_text(path):
    """A file's text, refusing one too large to be a design document."""
    if os.path.getsize(path) > MAX_BYTES:
        raise ValueError('%s is larger than %d MB: not read' % (path, MAX_BYTES // 1000000))
    with open(path, encoding='utf-8', errors='replace') as f:
        return f.read()


def cell(text, limit=120):
    """A value copied from a page into a Markdown table: one line, no table or code delimiters, capped."""
    return re.sub(r'\s+', ' ', re.sub(r'[|`<>]', ' ', str(text))).strip()[:limit]


def prose(text, limit=400):
    """One line of Markdown prose (outside a table): keeps comparisons like < 600 dp intact."""
    return re.sub(r'\s+', ' ', str(text)).strip()[:limit]

PRODUCT_SECTIONS = ['Product', 'People', 'Brand', 'Decisions', 'Learnings', 'Changelog']
REQUIREMENT_SECTIONS = ['Technical requirements', 'Conventions', 'Scope', 'Constraints']
MODAL = ('sheet', 'popover', 'alert', 'dialog', 'full-screen', 'bottom-sheet')
LEAVES = ('back', 'dismiss', 'system', 'end')
FLOOR = 'this skill designs from iOS, iPadOS, macOS, tvOS and watchOS 27 and from Android 13 (API 33)'
TECH_ROWS = ['Minimum OS', 'Built with', 'Devices and window sizes', 'Kind of app', 'Distribution']
TECH_COLUMNS = {'ios': 'iPhone', 'ipados': 'iPad', 'macos': 'Mac', 'tvos': 'Apple TV', 'watchos': 'Apple Watch', 'android': 'Android'}
APPLE = {'ios', 'ipados', 'macos', 'tvos', 'watchos'}
CHROME = {'navigation-bar', 'tab-bar', 'toolbar', 'sidebar', 'sheet', 'alert', 'dialog', 'inspector', 'menu', 'app-bar',
          'navigation-rail', 'bottom-sheet', 'snackbar', 'popover', 'split-view'}
INTERACTIVE_TAGS = {'button', 'input', 'select', 'textarea'}
INTERACTIVE_ROLES = {'button', 'switch', 'tab', 'checkbox', 'radio', 'menuitem'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}


class Node:
    def __init__(self, tag, attrs, parent, line):
        self.tag, self.attrs, self.parent, self.line, self.children, self.text = tag, dict(attrs), parent, line, [], ''

    def walk(self):
        stack = [self]
        while stack:
            node = stack.pop()
            yield node
            stack.extend(reversed(node.children))

    def inner_text(self):
        return ' '.join(n.text.strip() for n in self.walk() if n.text.strip())

    def has_text(self):
        return any(n.text.strip() or 'data-t' in n.attrs for n in self.walk())


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node('#root', {}, None, 0)
        self.cur = self.root
        self.raw = {}

    def handle_starttag(self, tag, attrs):
        node = Node(tag, [(k, v if v is not None else '') for k, v in attrs], self.cur, self.getpos()[0])
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, [(k, v if v is not None else '') for k, v in attrs], self.cur, self.getpos()[0]))

    def handle_endtag(self, tag):
        node = self.cur
        while node is not None and node.tag != tag:
            node = node.parent
        if node is not None and node.parent is not None:
            self.cur = node.parent

    def handle_data(self, data):
        self.cur.text += data


class Report:
    def __init__(self):
        self.items, self.not_run, self.passed, self.waived = [], [], [], []

    def add(self, severity, check, where, detail):
        self.items.append({'severity': severity, 'check': check, 'where': where, 'detail': detail})

    def waive(self, waivers):
        """Set aside the findings the person accepted, written in design.html's configuration with who and why. Never a P0."""
        kept, self.waived = [], []
        for i in self.items:
            w = next((w for w in waivers if isinstance(w, dict) and w.get('check') == i['check'] and w.get('why') and w.get('accepted')
                      and (not w.get('screen') or re.search(r'› %s\b' % re.escape(w['screen']), i['where'])) and (not w.get('platform') or w['platform'] in i['where'] + i['detail'] or i['check'] == 'unreachable')), None)
            (self.waived if w and i['severity'] != 'P0' else kept).append(dict(i, why=w['why']) if w and i['severity'] != 'P0' else i)
        self.items = kept

    def blocking(self):
        return [i for i in self.items if i['severity'] in ('P0', 'P1')]


def on_platform(screen, p):
    """A screen exists on every platform of the design unless its "platforms" names some."""
    return not screen.get('platforms') or p in screen['platforms']


def states_on(screen, p):
    """The screen's states on a platform: "statesOn" {state: [platforms]} keeps a state to some of them."""
    on = screen.get('statesOn') or {}
    return [x for x in screen.get('states') or ['default'] if x not in on or p in on[x]]


CONTROL = re.compile(r'^(Toggle|Switch|Picker|Stepper|Slider|TextField|SecureField|OutlinedTextField|DatePicker|Checkbox|RadioButton|UNNotification\w*)\b')
SIMPLE = re.compile(r'^(Button|TextButton|IconButton|Link|NavigationLink|LabeledContent|Label)\b')
SYSTEM_CLASS = {'ios-menu-item', 'mac-menu-item', 'md-menu-item', 'ios-alert', 'ios-dialog', 'mac-alert', 'ios-notification', 'mac-notification'}
BLOCK_TAGS = ('div', 'section', 'article', 'li', 'a', 'button', 'span', 'main', 'aside', 'footer')
LOOSE_NOT = re.compile(r'(^|[\s-])(nav|navbar|toolbar|tabbar|appbar|rail|source|menu|menubar|notification|alert|dialog|snackbar|home)(\s|-|$)')
CONTAINER = re.compile(r'(^|[\s-])(scroll|pad|page|stage|column)(\s|-|$)')
SECTION_CLASS = {'ios-section', 'mac-group', 'md-section'}


def texts_in(n):
    return [x for x in n.walk() if x.attrs.get('data-t') or (x.text or '').strip()]


def system_piece(n):
    """Whether the platform already has this whole piece: a control with its label, a menu's item, a notification."""
    native = n.attrs.get('data-native', '')
    if 'ToggleStyle' in native:
        return False
    if set(n.attrs.get('class', '').split()) & SYSTEM_CLASS or CONTROL.match(native):
        return True
    return bool(SIMPLE.match(native)) and len(texts_in(n)) <= 1


def pictured(n):
    return n.tag in ('img', 'svg') or 'data-icon' in n.attrs or 'data-use' in n.attrs


def has_structure(n):
    """A block with a structure of its own is a component even if one screen uses it: at least three pieces, among a
    symbol or drawing, texts and controls."""
    if n is None:
        return False
    nodes = [x for x in n.walk() if x is not n]
    words = [x for x in nodes if x.attrs.get('data-t') and x.tag != 'button']
    return len(words) + any(pictured(x) for x in nodes) + any(x.tag == 'button' for x in nodes) >= 3


def pieces(n):
    """What a block is made of, in order and whatever its classes are called: picture, title, text, control. Two blocks
    with the same pieces are the same structure."""
    out = []
    for x in n.walk():
        if x is n or any(p.tag == 'button' and p is not n for p in ancestors(x) if p is not n and n in list(ancestors(p))):
            continue
        if x.tag == 'button' or x.attrs.get('role') in INTERACTIVE_ROLES:
            out.append('control')
        elif x.attrs.get('data-t'):
            out.append('title' if x.tag in ('h1', 'h2', 'h3', 'h4', 'strong') else 'text')
        elif pictured(x):
            out.append('part:' + x.attrs['data-use'] if 'data-use' in x.attrs else 'picture')
    return tuple(out)


def loose_block(n):
    """A block of any kind drawn by hand on a screen: the smallest element with three pieces or more that is neither the
    system's, nor a bar, nor a container of rows or sections, nor a part of a library component."""
    if n.tag not in BLOCK_TAGS or 'data-use' in n.attrs:
        return False
    for x in [n] + list(ancestors(n)):
        if {'data-bar', 'data-library'} & set(x.attrs) or x.tag in ('header', 'nav') or system_piece(x) or LOOSE_NOT.search(x.attrs.get('class', '')):
            return False
    if 'data-presentation' in n.attrs or CONTAINER.search(n.attrs.get('class', '')) or STRUCTURAL_CLASS.search(n.attrs.get('class', '')) or STRUCTURAL_NATIVE.match(n.attrs.get('data-native', '')):
        return False
    inside = [x for x in n.walk() if x is not n]
    if any({'data-bar', 'data-presentation'} & set(x.attrs) or x.tag in ('header', 'nav', 'input', 'textarea', 'select') or STRUCTURAL_CLASS.search(x.attrs.get('class', '')) for x in inside):
        return False
    kinds = {k.split(':')[0] for k in pieces(n)}
    return has_structure(n) and len(kinds) >= 2 and not any(x.tag in BLOCK_TAGS and loose_block(x) for x in inside)


def interactive(n):
    return n.tag in INTERACTIVE_TAGS or n.attrs.get('role') in INTERACTIVE_ROLES or (n.tag == 'a' and 'href' in n.attrs) or 'data-hit' in n.attrs


def check_product(path, r):
    if not os.path.exists(path):
        r.add('P1', 'no-product-context', path, 'the product context is missing: nothing may be designed before it exists')
        return
    text = read_text(path)
    heads = re.findall(r'^## +(.+?)\s*$', text, re.M)
    for s in PRODUCT_SECTIONS:
        if s not in heads:
            r.add('P2', 'product-section-missing', path, 'no "## %s" section' % s)
    opened = len(re.findall(r'(?<!`)<!--\s*open\s*-->(?!`)', text))
    if opened:
        r.add('P1', 'product-open', path, '%d section(s) still marked <!-- open -->: settle them or record them as assumptions' % opened)
    layout = re.search(r'native-app-designer [\d.]+ · layout (\d+)', text)
    if not layout or int(layout.group(1)) != LAYOUT:
        r.add('P2', 'layout-old', path, 'this folder was not written for this layout: layout %d has one design.html, no STRUCTURE.md, structure.json, '
              'system.html or HANDOFF.md, and every document opens with <!-- native-app-designer <version> · layout %d -->' % (LAYOUT, LAYOUT))
    if not re.search(r'\*\*Document version:\*\*\s*v\d+', text):
        r.add('P2', 'product-version', path, 'no "**Document version:** vN" line')
    r.passed.append('product context present')


def check_placeholders(path, r):
    """A document still holding its template's bracketed placeholders was copied and never filled."""
    template = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'templates', os.path.basename(path))
    if not os.path.exists(path) or not os.path.exists(template):
        return
    text = read_text(path)
    left = [p for p in sorted(set(re.findall(r'\[[^\]\n]{3,}\]|YYYY-MM-DD', read_text(template)))) if p in text]
    if left:
        r.add('P1', 'template-left-unfilled', path, '%d placeholder(s) of the template are still there (%s%s): write what is known, or mark it open'
              % (len(left), '; '.join(p[:40] for p in left[:3]), '…' if len(left) > 3 else ''))


def check_requirements(path, r):
    if not os.path.exists(path):
        r.add('P1', 'no-requirements', path, 'REQUIREMENTS.md is missing: where the product runs and what its first version must do come before any structure')
        return
    text = read_text(path)
    heads = re.findall(r'^## +(.+?)\s*$', text, re.M)
    for s in REQUIREMENT_SECTIONS:
        if s not in heads:
            r.add('P1' if s in ('Technical requirements', 'Conventions') else 'P2', 'requirements-section-missing', path, 'no "## %s" section' % s)
    opened = len(re.findall(r'(?<!`)<!--\s*open\s*-->(?!`)', text))
    if opened:
        r.add('P1', 'requirements-open', path, '%d section(s) still marked <!-- open -->: settle them or record them as assumptions' % opened)
    r.passed.append('requirements present')


def below_floor(column, value):
    """True when a Minimum OS cell names a version older than the ones this skill designs for."""
    if column == 'Android':
        m = re.search(r'API\s*(?:level\s*)?(\d+)', value, re.I)
        if m:
            return int(m.group(1)) < 33
        m = re.search(r'Android\s*(\d+)', value, re.I)
        return bool(m) and int(m.group(1)) < 13
    m = re.search(r'(\d+)', value)
    return bool(m) and int(m.group(1)) < 27


def technical_table(path):
    """The rows of REQUIREMENTS.md › Technical requirements, as lists of cells; None when the section is missing."""
    if not os.path.exists(path):
        return None
    m = re.search(r'^## +Technical requirements[ \t]*$(.*?)(?=^## |\Z)', read_text(path), re.M | re.S)
    if not m:
        return None
    return [[c.strip() for c in line.strip().strip('|').split('|')] for line in m.group(1).splitlines() if line.strip().startswith('|')]


def first_version_platforms(path):
    """Before design.html exists, the platforms in play are the ones REQUIREMENTS.md marks «In the first version»."""
    rows = technical_table(path) or []
    first = next((row for row in rows[1:] if row and row[0].strip('* ') == 'In the first version'), None)
    if not first:
        return []
    back = {v: k for k, v in TECH_COLUMNS.items()}
    return [back[col] for i, col in enumerate(rows[0]) if col in back and i < len(first) and first[i]
            and not re.match(r'(no\b|—|-+$|\[)', first[i].lower())]


def check_technical(path, platforms, r):
    """Where the product runs is settled before the structure: every platform the structure names has its row cells."""
    if not os.path.exists(path):
        return
    text = read_text(path)
    m = re.search(r'^## +Technical requirements[ \t]*$(.*?)(?=^## |\Z)', text, re.M | re.S)
    if not m:
        r.add('P1' if platforms else 'P2', 'no-technical-requirements', path,
              'no "## Technical requirements" section: where the product runs (minimum OS, what it is built with, devices, '
              'kind of app, distribution) is settled before the structure')
        return
    rows = [[c.strip() for c in line.strip().strip('|').split('|')] for line in m.group(1).splitlines() if line.strip().startswith('|')]
    header = rows[0] if rows else []
    table = {row[0].strip('* '): row for row in rows[1:]}
    before = len(r.items)
    for p in platforms:
        col = TECH_COLUMNS.get(p, p)
        if col not in header:
            r.add('P1', 'technical-requirement-missing', path, 'the structure names %s, and Technical requirements has no %s column' % (p, col))
            continue
        i = header.index(col)
        for name in TECH_ROWS:
            row = table.get(name, [])
            value = row[i] if i < len(row) else ''
            if not value or value in ('—', '-', '?') or value.startswith('[') or re.fullmatch(r'open', value, re.I) or re.search(r'[*_]open[*_]', value, re.I):
                r.add('P1', 'technical-requirement-missing', path,
                      '%s › %s is empty or open: settle it, or record it as assumed, before the structure' % (col, name))
            elif name == 'Minimum OS' and below_floor(col, value):
                r.add('P1', 'below-the-floor', path, '%s › Minimum OS is "%s": %s. Design for those versions and write those first and the project\'s lower target after them' % (col, value[:40], FLOOR))
    for name in re.findall(r'^- \*\*([^*\n]+?):?\*\*:?[ \t]*[*_]open[*_][ \t]*$', m.group(1), re.M | re.I):
        r.add('P2', 'technical-requirement-open', path, '"%s" is still open: settle it now if this session can, or name it in the reply' % name.strip(': '))
    if platforms and len(r.items) == before:
        r.passed.append('technical requirements filled in for: ' + ', '.join(platforms))


def check_graph(cfg, name, r):
    """The screens as a graph, read from design.html's configuration: every screen says how it is presented, what each
    touch does and where it leads; nothing is a dead end, everything can be reached, every presentation can be left."""
    screens = {sc.get('id'): sc for sc in cfg.get('screens', []) if not sc.get('system')}
    if not screens:
        return
    for sid, sc in screens.items():
        where = '%s › %s' % (name, sid)
        targets = [t.get('to') for t in sc.get('touch') or [] if isinstance(t, dict)]
        if not sc.get('presentation'):
            r.add('P1', 'no-presentation', where, 'the screen does not say how it is presented ("presentation": root, tab, push, sheet, popover, dialog, window)')
        for t in sc.get('touch') or []:
            if not isinstance(t, dict) or not t.get('do') or not t.get('then'):
                r.add('P1', 'touch-incomplete', where, 'each entry of "touch" says what the person does ("do") and what happens ("then")')
        for to in targets:
            if to and to not in screens and to not in LEAVES:
                r.add('P1', 'broken-exit', where, 'a touch leads to "%s", which is not a screen of the design' % to)
        if sc.get('presentation') in MODAL and not [t for t in targets if t in ('dismiss', 'back')]:
            r.add('P0', 'no-way-out', where, 'a %s with no touch that closes it ("to": "dismiss")' % sc.get('presentation'))
        if not sc.get('touch') and not sc.get('terminal'):
            r.add('P1', 'dead-end', where, 'no "touch" and not marked "terminal": say what each touch does and where it leads')
    start = cfg.get('start') if cfg.get('start') in screens else next(iter(screens))
    seen, queue = {start}, [start]
    while queue:
        for t in screens[queue.pop()].get('touch') or []:
            to = t.get('to') if isinstance(t, dict) else None
            if to in screens and to not in seen:
                seen.add(to)
                queue.append(to)
    for sid, sc in screens.items():
        if sid not in seen and not sc.get('from') and sc.get('presentation') not in ('tab', 'root', 'window'):
            r.add('P1', 'unreachable', '%s › %s' % (name, sid), 'no touch on any screen leads here from "%s"; if it opens from a screen nobody asked to draw, say which in its "from"' % start)
    r.passed.append('screen graph: %d screens, every one reachable and leavable' % len(screens) if len(seen) >= len([1 for sc in screens.values()]) else 'screen graph read: %d screens' % len(screens))


COMPONENTS = {}
BAR_PART = re.compile(r'(^|[\s-])(tab|tabs|tabbar|nav|navbar|rail|source|loading|alert|dialog|snackbar)(\s|-|$)')
SYSTEM_SINGLETON_NATIVE = {'ProgressView', 'CircularProgressIndicator', 'AlertDialog', 'Snackbar'}
STRUCTURAL_CLASS = re.compile(r'(^|\s)(ios-section|ios-rows|ios-form|md-layout|md-pane|md-list|md-section)(\s|$)')
STRUCTURAL_NATIVE = re.compile(r'^(Section|List|Form|NavigationSuiteScaffold|ListDetailPaneScaffold|SupportingPaneScaffold|NavigationSplitView)\b')


def width_branch(n):
    """'wide' or 'narrow' when the node, or a container of it, is drawn only at some widths (data-min-width /
    data-max-width), so a FAB in the rail and one in the bar are one FAB at any width."""
    for x in [n] + list(ancestors(n)):
        if 'data-min-width' in x.attrs:
            return 'wide'
        if 'data-max-width' in x.attrs:
            return 'narrow'
    return ''


def at_any_width(nodes):
    """How many of these nodes are on screen at once at the worst width."""
    branches = [width_branch(n) for n in nodes]
    return branches.count('') + max(branches.count('wide'), branches.count('narrow'))
LOOSE = {}
REPEATS = {}


def component_definitions(design):
    """Read the components defined once on the system page."""
    path = os.path.join(design, 'design.html')
    if not os.path.exists(path):
        path = os.path.join(design, 'system.html')
    found = {}
    if not os.path.exists(path):
        return found
    tree = Tree()
    tree.feed(read_text(path))
    for t in tree.root.walk():
        if t.tag != 'template' or 'data-component' not in t.attrs or 'data-screen' in t.attrs:
            continue
        params, optional = set(), set()
        for n in t.walk():
            for value in n.attrs.values():
                optional.update(re.findall(r'\{([a-z][\w-]*)\?\}', value, re.I))
                params.update(re.findall(r'\{([a-z][\w-]*)\}', value, re.I))
            if n.text:
                params.update(re.findall(r'\{([a-z][\w-]*)\}', n.text, re.I))
        first = next((c for c in t.children if c.tag), None)
        native = (first.attrs.get('data-native') or first.attrs.get('data-library') or ('custom: ' + first.attrs['data-custom'] if 'data-custom' in first.attrs else '')) if first else ''
        for p in t.attrs.get('data-platform', '').split():
            found.setdefault(t.attrs['data-component'], {})[p] = {
                'params': params, 'optional': optional - params, 'native': native, 'text': any(n.attrs.get('data-t') or 'aria-label' in n.attrs.get('data-t-attr', '') for n in t.walk()),
                'when': t.attrs.get('data-use-when', ''), 'avoid': t.attrs.get('data-avoid-when', ''),
                'level': t.attrs.get('data-level', ''), 'parts': t.attrs.get('data-parts', '').split(),
                'node': t,
            }
    return found


MENU_ORDER = ['app', 'file', 'edit', 'format', 'view', 'window', 'help']


def check_menu_bar(cfg, templates, name, keys, r):
    """On the Mac every command is in the menu bar, so its menus are part of the design."""
    menus = cfg.get('menuBar')
    if not menus:
        r.add('P1', 'no-menu-bar', name, 'a Mac page with no "menuBar" in its configuration: declare the menus, the commands the product adds and their shortcuts')
        return
    roles = [m.get('role') for m in menus if m.get('role') in MENU_ORDER]
    if roles != sorted(roles, key=MENU_ORDER.index) or menus[0].get('role') != 'app':
        r.add('P2', 'menu-bar-order', name, 'the menus are out of the system\'s order: the app menu, File, Edit, Format, View, the product\'s own, Window, Help')
    commands, shortcuts = set(), {}
    for m in menus:
        keys.add(m.get('title', ''))
        for it in m.get('items') or []:
            if it == '-' or not it:
                continue
            keys.add(it[0])
            commands.add(it[0])
            if len(it) > 1 and it[1]:
                shortcuts.setdefault(it[1], []).append(it[0])
    for shortcut, owners in sorted(shortcuts.items()):
        if len(owners) > 1:
            r.add('P1', 'menu-shortcut-duplicate', name, '%s is the shortcut of %d commands: %s' % (shortcut, len(owners), ', '.join(owners)))
    for t in templates:
        if 'macos' not in t.attrs.get('data-platform', '').split():
            continue
        for n in t.walk():
            if n.tag == 'button' and 'data-bar-item' in n.attrs:
                at = '%s › %s (macos) line %d' % (name, t.attrs['data-screen'], n.line)
                command = n.attrs.get('data-command')
                if not command:
                    r.add('P2', 'command-not-in-menu', at, 'a toolbar button with no data-command: name the menu-bar command that does the same, since a toolbar can be hidden or customised')
                elif command not in commands:
                    r.add('P1', 'command-unknown', at, 'data-command "%s" is not an item of the page\'s menuBar' % command)


def check_page(path, structure, r):
    name = os.path.basename(path)
    tree = Tree()
    tree.feed(read_text(path))
    nodes = list(tree.root.walk())

    def block(node_id):
        for n in nodes:
            if n.tag == 'script' and n.attrs.get('id') == node_id:
                try:
                    return json.loads(n.text)
                except ValueError as e:
                    r.add('P0', 'page-json', '%s › #%s' % (name, node_id), 'not valid JSON: %s' % e)
        return None
    cfg, strings = block('pd-config'), block('pd-strings') or {}
    left = sorted(k for k, v in (('home.title', 'Notes'), ('sys.row', 'A note')) if (strings.get('en') or {}).get(k) == v)
    if left and len((cfg or {}).get('screens') or []) > 1:
        r.add('P1', 'sample-left', name, 'the sample screen or component of the template is still here (%s): take it out' % ', '.join(left))
    if cfg is None:
        r.add('P0', 'page-config', name, 'no #pd-config block: the page cannot render')
        return
    html = next((n for n in nodes if n.tag == 'html'), None)
    if html is None or not html.attrs.get('lang'):
        r.add('P2', 'page-lang', name, 'the page declares no language (<html lang>)')
    for st in [n for n in nodes if n.tag == 'style']:
        r.add('P1', 'inline-style-block', name, '<style> block found inside HTML: keep design.html pure semantic HTML5 and place all styling in external CSS (kit/ios.css, kit/android.css, kit/tokens.css)')
    for el in nodes:
        if 'style' in el.attrs and set((el.attrs.get('class') or '').split()) & {'ios-alert', 'ios-dialog', 'mac-alert'}:
            r.add('P1', 'styled-system-alert', name, 'an alert or confirmation dialog has a style attribute: the system draws it')
    folder = os.path.dirname(path)
    for base, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if d != 'kit']
        for f in files:
            if f.endswith('.css'):
                with open(os.path.join(base, f), encoding='utf-8', errors='replace') as fh:
                    css = re.sub(r'/\*.*?\*/', '', fh.read(), flags=re.S)
                    rules = re.findall(r'\.(?:ios-alert|ios-dialog|mac-alert)(?![\w-])[^{}]*\{([^{}]*)\}', css)
                    if any(re.search(r'(?<![\w-])(color|background[\w-]*|font[\w-]*|border[\w-]*|box-shadow|(backdrop-)?filter|opacity|text-transform)\s*:', x) for x in rules):
                        r.add('P1', 'styled-system-alert', f, 'the file styles an alert or confirmation dialog: the system draws it')
    system = cfg.get('kind') == 'system'
    known = {x.get('id') for x in structure.get('screens', [])} if structure and not system else set()
    templates = [n for n in nodes if n.tag == 'template' and 'data-screen' in n.attrs]
    definitions = [n for n in nodes if n.tag == 'template' and 'data-component' in n.attrs and 'data-screen' not in n.attrs]
    languages = cfg.get('languages') or list(strings.keys())
    base_strings = strings.get(languages[0] if languages else '', {}) or {}
    undrawn = []
    for sc in cfg.get('screens', []):
        if known and sc.get('id') not in known:
            r.add('P1', 'screen-not-in-structure', '%s › %s' % (name, sc.get('id')), 'the page draws a screen its configuration does not list')
        drawn_on = [p for p in cfg.get('platforms', [])
                    if any(t.attrs['data-screen'] == sc.get('id') and p in t.attrs.get('data-platform', '').split() for t in templates)]
        for st, where_on in (sc.get('statesOn') or {}).items():
            if st not in (sc.get('states') or []) or not set(where_on) <= set(cfg.get('platforms', [])):
                r.add('P1', 'states-on-unknown', '%s › %s' % (name, sc.get('id')), '"statesOn" names "%s" on %s: the state must be in "states" and the platforms in the design' % (st, ', '.join(where_on)))
        if not drawn_on:
            undrawn.append(str(sc.get('id')))
        for p in cfg.get('platforms', []):
            if drawn_on and p not in drawn_on and on_platform(sc, p):
                r.add('P1', 'missing-design', '%s › %s' % (name, sc.get('id')), 'no template for %s: draw it, or list in the screen\'s "platforms" the ones where it exists' % p)
            if p in drawn_on and not on_platform(sc, p):
                r.add('P1', 'drawn-where-it-does-not-exist', '%s › %s' % (name, sc.get('id')), 'the page draws it on %s, which its "platforms" leaves out' % p)
        if not system and not sc.get('system') and drawn_on:
            lacking = [p for p in drawn_on if not ((sc.get('notes') or {}).get(p) or {}).get('structure') or not ((sc.get('notes') or {}).get(p) or {}).get('tips')]
            if lacking:
                r.add('P1', 'screen-notes-missing', '%s › %s' % (name, sc.get('id')), 'no notes for whoever builds it on %s: in the configuration, "notes" says which native structure the screen is '
                      'and gives the tips (what the system draws by itself, the style or role that gives the look, how it adapts)' % ', '.join(lacking))
    if undrawn:
        r.add('P2', 'not-drawn-yet', name, 'written in the configuration and not drawn on any platform yet (%s): right at the structure stage, '
              'a gap once the screens are being reviewed' % ', '.join(undrawn))
    keys = set()
    for t in templates + definitions:
        screen = t.attrs.get('data-screen')
        where = '%s › %s (%s)' % (name, screen or 'component ' + t.attrs['data-component'], t.attrs.get('data-platform', '?'))
        if not screen:
            first = next((c for c in t.children if c.tag), None)
            screen_chrome = {'ios-nav', 'ios-tabbar', 'ios-sheet', 'ios-fullscreen-stage', 'md-appbar', 'md-navbar', 'md-rail', 'md-fullscreen-stage', 'mac-window'}
            if any(screen_chrome & set(n.attrs.get('class', '').split()) or 'data-presentation' in n.attrs for n in t.walk()):
                r.add('P1', 'component-is-screen', where, 'product component contains full-screen/navigation chrome: keep full screens as screen templates, and define only genuinely reusable Atoms/Molecules/Organisms as components')
            sections = [n for n in t.walk() if n is not t and (set(n.attrs.get('class', '').split()) & SECTION_CLASS or n.attrs.get('data-native', '').strip() == 'Section')]
            sections = [n for n in sections if not any(a in sections for a in ancestors(n))]
            if len(sections) >= 2 or (first is not None and (first in sections or re.match(r'^(Form|List|Section)\s*(\(|$)', first.attrs.get('data-native', '').strip()))):
                r.add('P1', 'component-is-section', where, 'the component holds sections or a whole Form, which is part of a screen: write the sections on the screen and keep as components only the pieces inside that repeat with other data')
            elif first is not None and 'data-custom' not in first.attrs and 'onoff' not in first.attrs.get('class', '').split() and system_piece(first):
                r.add('P2' if 'data-library' in first.attrs else 'P1', 'native-wrapped-as-component', where, '%s is already a whole piece of the platform: use it directly on the screen; what repeats is the system\'s, not the product\'s' % (first.attrs.get('data-native') or first.attrs.get('class')))
            if first is None or ('data-native' not in first.attrs and 'data-library' not in first.attrs and 'data-custom' not in first.attrs):
                r.add('P1', 'unmapped-component', where, 'the component\'s first element names neither what it is made of (data-native / data-library) nor that it is custom (data-custom); if it is one system control and nothing else, it is not a component: write it on the screen')
            cname = t.attrs['data-component']
            cparams = set()
            for p in t.attrs.get('data-platform', '').split():
                cparams.update((COMPONENTS.get(cname, {}).get(p) or {}).get('params') or ())
            if cparams:
                sample = dict(pair.split(':', 1) for pair in t.attrs.get('data-sample', '').split() if ':' in pair)
                missing_s = sorted(cparams - set(sample))
                if missing_s:
                    r.add('P1', 'component-sample-missing', where, 'component defines {%s} but data-sample does not provide %s (Components view would render raw {param})' % ('}, {'.join(sorted(cparams)), ', '.join(missing_s)))
        for n in t.walk():
            at = '%s line %d' % (where, n.line)
            a = n.attrs
            if 'data-t' in a and not a['data-t'].startswith('{'):
                keys.add(a['data-t'])
            for pair in a.get('data-t-attr', '').split():
                if not pair.split(':', 1)[-1].startswith('{'):
                    keys.add(pair.split(':', 1)[-1])
            if 'data-use' in a:
                given = dict(pair.split(':', 1) for pair in a.get('data-with', '').split() if ':' in pair)
                keys.update(v for v in given.values() if v in base_strings)
                for p in t.attrs.get('data-platform', '').split():
                    spec = COMPONENTS.get(a['data-use'], {}).get(p)
                    if spec is None:
                        r.add('P1', 'component-missing', at, 'uses the component "%s", which design.html does not define for %s' % (a['data-use'], p))
                    elif spec['params'] - set(given):
                        r.add('P1', 'component-argument-missing', at, '"%s" is used without %s: pass it in data-with' % (a['data-use'], ', '.join(sorted(spec['params'] - set(given)))))
            elif (screen and 'data-native' in a and n.tag not in ('header', 'nav', 'footer', 'main') and 'data-bar' not in a and 'data-presentation' not in a
                  and not BAR_PART.search(a.get('class', '')) and a.get('data-native') not in SYSTEM_SINGLETON_NATIVE
                  and not STRUCTURAL_CLASS.search(a.get('class', '')) and not STRUCTURAL_NATIVE.match(a.get('data-native', ''))):
                kids = [c for c in n.children if c.tag]
                if len(kids) >= 2 and not system_piece(n):
                    signature = (t.attrs.get('data-platform', ''), n.tag, a.get('class', ''), a['data-native'], tuple((c.tag, c.attrs.get('class', '')) for c in kids))
                    entry = REPEATS.setdefault(signature, {'n': 0, 'screens': set(), 'sample': '%s (%s)' % (a['data-native'], a.get('class', n.tag))})
                    if a.get('data-state') and a['data-state'] in entry.setdefault('states', set()) or not a.get('data-state') or not entry['n']:
                        entry['n'] += 1
                    entry.setdefault('states', set()).add(a.get('data-state'))
                    entry['screens'].add('%s › %s' % (name, screen))
            if screen and not system and loose_block(n):
                LOOSE.setdefault((name, pieces(n)), []).append((t.attrs.get('data-platform', ''), screen, n.line, a.get('data-native') or a.get('class') or n.tag))
            if 'data-presentation' in a:
                inside = list(n.walk())
                if not any('data-dismiss' in x.attrs for x in inside) and not a.get('data-dismiss-by'):
                    r.add('P0', 'no-way-out', at, 'a %s with no way to close it: add the platform\'s Cancel, Close or Done (data-dismiss) or say how it is dismissed (data-dismiss-by)' % a['data-presentation'])
                elif not any('data-dismiss' in x.attrs for x in inside) and any(x.tag in ('input', 'textarea', 'select') for x in inside):
                    r.add('P1', 'no-way-out', at, 'a %s with fields and no Cancel or Done button' % a['data-presentation'])
            if a.get('data-native', '').startswith('confirmationDialog') or 'ios-dialog' in a.get('class', '').split():
                choices = [x for x in n.walk() if x is not n and x.tag == 'button' and '.cancel' not in x.attrs.get('data-native', '')]
                if len(choices) < 2:
                    r.add('P1', 'single-choice-dialog', at, 'a confirmationDialog with %s: confirming one action is an alert with Cancel; the dialog is for choosing between two or more' % ('a single action' if choices else 'no action'))
            if a.get('data-role') == 'destructive' and 'data-confirm' not in a and 'data-undo' not in a:
                r.add('P1', 'destructive-unguarded', at, 'a destructive action that says neither how it is confirmed (data-confirm) nor how it is undone (data-undo)')
            if 'data-component' in a and n.tag != 'template' and 'data-native' not in a and 'data-library' not in a and 'data-custom' not in a:
                r.add('P1', 'unmapped-component', at, '"%s" names no native/library component (data-native / data-library) and is not declared custom (data-custom)' % a['data-component'])
            if 'data-custom' in a and a.get('data-component') in CHROME:
                r.add('P0', 'custom-chrome', at, 'the platform has its own %s: use it instead of a custom one' % a['data-component'])
            if 'data-custom' in a and len(a['data-custom'].strip()) < 12:
                r.add('P1', 'custom-without-reason', at, 'a custom component needs its reason and the person\'s yes, recorded in data-custom')
            if interactive(n) and n.tag not in ('input', 'select', 'textarea'):
                if not n.has_text() and not a.get('aria-label') and 'aria-label' not in a.get('data-t-attr', '') and not a.get('title') and not any(has_component_text(x, t) for x in n.walk() if 'data-use' in x.attrs):
                    r.add('P1', 'no-label', at, 'a control with no text and no accessibility label')
            if n.tag in ('input', 'textarea', 'select') and not (a.get('aria-label') or 'aria-label' in a.get('data-t-attr', '') or a.get('aria-labelledby') or a.get('id')):
                r.add('P1', 'no-label', at, 'a field with no visible label or aria-label (placeholder alone is not a label)')
            if 'data-truncate' in a:
                ncls = set(a.get('class', '').split())
                if ({'ios-mono', 'md-mono', 't-mono'} & ncls) or n.tag in ('code', 'button', 'a'):
                    r.add('P1', 'truncate-critical-data', at, 'do not apply data-truncate to monospaced/critical identifiers or interactive buttons')
            if 'ios-empty' in a.get('class', '').split():
                for ch in n.children:
                    if ch.tag and ch.tag != 'i' and any('data-icon' in c.attrs for c in ch.walk() if c is not ch):
                        r.add('P1', 'ios-empty-custom-badge', at, 'ContentUnavailableView (.ios-empty) must use a bare <i data-icon="..."> SF Symbol without a colored badge wrapper unless explicitly requested')
            card_cls = {'ios-card', 'ios-hero-card', 'ios-tile', 'md-card', 'md-hero-card', 'md-media-card'}
            if card_cls & set(a.get('class', '').split()):
                if any(card_cls & set(p.attrs.get('class', '').split()) for p in ancestors(n)):
                    r.add('P1', 'nested-cards', at, 'card nested inside another card: flatten to one level of grouping')
            if n.text and re.search(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]', n.text):
                r.add('P1', 'emoji-in-ui', at, 'literal emoji in UI template: use an official SF Symbol / Material Symbol via <i data-icon="...">')
            if a.get('data-use') and a.get('data-with') and KNOWN_ICONS:
                for tok in a['data-with'].split():
                    if tok.startswith('icon:'):
                        ik = tok.split(':', 1)[1]
                        if ik not in KNOWN_ICONS:
                            r.add('P1', 'unknown-symbol', at, 'data-with icon "%s" is not in kit/icons.js (must map to an official SF Symbol / Material Symbol)' % ik)
            if n.tag == 'img' and 'alt' not in a and 'alt:' not in a.get('data-t-attr', ''):
                r.add('P1', 'no-alt', at, 'an image with no alt text (alt="" if it is decoration)')
            if n.attrs.get('data-icon') and not n.attrs['data-icon'].startswith('{'):
                icon_key = n.attrs['data-icon']
                if KNOWN_ICONS and icon_key not in KNOWN_ICONS:
                    r.add('P1', 'unknown-symbol', at, 'icon "%s" is not in kit/icons.js (must map to an official SF Symbol / Material Symbol)' % icon_key)
            if 'data-status' in a and not n.has_text() and not a.get('aria-label'):
                r.add('P1', 'colour-alone', at, 'a state shown by colour alone: add its word or symbol')
            style = a.get('style', '')
            if style.strip():
                r.add('P1', 'inline-style-attr', at, 'inline style="..." attribute in HTML template: move styling to external CSS classes so HTML stays pure semantic HTML5')
            if n.text.strip() and 'data-t' not in a and n.tag not in ('script', 'style', 'template') and re.search(r'[A-Za-zÀ-ÿ]{3,}', n.text) and len(languages) > 1:
                r.add('P2', 'untranslated-text', at, 'text typed into the page ("%s"): move it to #pd-strings so every language shows it' % n.text.strip()[:30])
        t_plats = set(t.attrs.get('data-platform', '').split())
        if t_plats == {'android'}:
            if any(any(c.startswith('ios-') for c in n.attrs.get('class', '').split()) for n in t.walk()):
                r.add('P1', 'platform-transplant', where, 'iOS (.ios-*) class used inside an Android template')
        if t_plats and t_plats <= APPLE:
            if any(any(c.startswith('md-') for c in n.attrs.get('class', '').split()) for n in t.walk()):
                r.add('P1', 'platform-transplant', where, 'Android (.md-*) class used inside an Apple template')
        for plat, foreign in (('tvos', ('ios-', 'mac-', 'watch-')), ('watchos', ('ios-', 'mac-', 'tv-'))):
            if t_plats == {plat} and any(c.startswith(foreign) for n in t.walk() for c in n.attrs.get('class', '').split()):
                r.add('P1', 'platform-transplant', where, 'another platform\'s classes used inside a %s template' % plat)
        if not screen:
            continue
        prim = [n for n in t.walk() if n.attrs.get('data-prominence') == 'primary' and not any(p.attrs.get('data-presentation') or 'data-state' in p.attrs for p in ancestors(n)) and 'data-state' not in n.attrs]
        if at_any_width(prim) > 1:
            r.add('P1', 'two-primary-actions', where, '%d primary actions in one screen at one width' % at_any_width(prim))
        if 'ios' in t.attrs.get('data-platform', '').split():
            for bar in t.walk():
                bcls = bar.attrs.get('class', '').split()
                if 'ios-nav' in bcls or 'ios-stream-bar' in bcls:
                    for el in bar.walk():
                        if el is bar:
                            continue
                        cls = el.attrs.get('class', '').split()
                        if 'ios-bar-btn' in cls:
                            has_text = any('data-t' in c.attrs for c in el.walk() if c is not el) or ('data-t' in el.attrs)
                            if (has_text or 'icon' not in cls) and not el.attrs.get('data-bar-text'):
                                r.add('P1', 'ios-bar-text-button', where, 'iOS 27 Liquid Glass top bar button must be icon-only (.ios-bar-btn.icon with SF Symbol + aria-label); Edit, Select or an informative value stays in words with data-bar-text="reason"')
                        if 'ios-status-pill' in cls or el.attrs.get('data-use') == 'status-pill':
                            r.add('P1', 'ios-nav-text-pill', where, 'iOS 27 top bar must not contain a text status pill; put status in the centered navigation subtitle or ContentUnavailableView')
        if t_plats == {'android'}:
            fabs = [n for n in t.walk() if 'md-fab' in n.attrs.get('class', '').split() and 'data-state' not in n.attrs]
            if at_any_width(fabs) > 1:
                r.add('P1', 'android-multiple-fabs', where, '%d unconditional FloatingActionButtons on one Android screen at one width (max 1)' % at_any_width(fabs))
        if t_plats and t_plats <= APPLE:
            if any('ios-camera-stage' in n.attrs.get('class', '').split() for n in t.walk()) and 'dark-canvas' not in t.attrs.get('data-class', '').split():
                r.add('P1', 'dark-canvas-missing', where, 'screen with .ios-camera-stage must declare data-class="dark-canvas" so status bar and controls stay white on black')
        sc_obj = next((x for x in cfg.get('screens', []) if str(x.get('id')) == str(screen)), {})
        is_sheet = (t.attrs.get('data-presentation') == 'sheet') or (sc_obj.get('presentation') == 'sheet')
        if is_sheet:
            has_bar_add = any('ios-bar-btn' in n.attrs.get('class', '').split() and any(c.attrs.get('data-icon') in ('add', 'plus') for c in n.walk()) for n in t.walk())
            has_footer_prim = any(f.tag == 'footer' and any(c.attrs.get('data-prominence') == 'primary' for c in f.walk()) for f in t.walk())
            if has_bar_add and has_footer_prim:
                r.add('P1', 'redundant-sheet-action', where, 'sheet duplicates the primary action in both the top toolbar (+) and the bottom footer CTA; keep one canonical slot')
        sc_states = set(sc_obj.get('states') or [])
        has_error_unavailable = any(
            ('error' in (n.attrs.get('data-state', '').split()) or 'loading' in (n.attrs.get('data-state', '').split())) and
            ('ContentUnavailableView' in n.attrs.get('data-native', '') or 'ProgressView' in n.attrs.get('data-native', '') or 'ios-empty' in n.attrs.get('class', '').split() or n.attrs.get('data-use') == 'status-canvas')
            for n in t.walk()
        )
        if ('error' in sc_states or 'loading' in sc_states) and len(sc_states) > 1 and has_error_unavailable:
            for ftr in t.walk():
                if ftr.tag == 'footer' and 'data-state' not in ftr.attrs and 'data-not-state' not in ftr.attrs:
                    has_non_error_cta = any(c.attrs.get('data-prominence') == 'primary' and 'data-state' not in c.attrs for c in ftr.walk())
                    if has_non_error_cta:
                        r.add('P1', 'state-leak-footer', where, 'unconditional <footer> primary dock leaks into error/loading state; scope it with data-state or data-not-state')
    if 'macos' in cfg.get('platforms', []):
        check_menu_bar(cfg, templates, name, keys, r)
    for lang in languages:
        missing = sorted(k for k in keys if k not in (strings.get(lang) or {}))
        if missing:
            r.add('P1', 'missing-translation', '%s › %s' % (name, lang), '%d string(s) missing: %s' % (len(missing), ', '.join(missing[:6]) + ('…' if len(missing) > 6 else '')))
    for sc in ([] if system else [x for x in cfg.get('screens', []) if not x.get('system')]):
        if len(sc.get('states') or []) < 2 and sc.get('presentation') not in ('dialog', 'alert') and not sc.get('singleState') and str(sc.get('id')) not in undrawn:
            r.add('P1', 'only-one-state', '%s › %s' % (name, sc.get('id')), 'the page shows one state only')
    r.passed.append('%s: %d templates, %d strings read' % (name, len(templates), len(keys)))


def has_component_text(use, tpl):
    """Whether the component used inside a control shows some text on every platform of its template."""
    specs = [COMPONENTS.get(use.attrs['data-use'], {}).get(p) for p in tpl.attrs.get('data-platform', '').split()]
    return bool(specs) and all(s and s.get('text') for s in specs)


def component_set(design, r):
    """The components seen together: one used in a single place, and two that draw the same thing."""
    path = os.path.join(design, 'design.html')
    if not COMPONENTS or not os.path.exists(path):
        return
    tree = Tree()
    tree.feed(read_text(path))
    templates = [n for n in tree.root.walk() if n.tag == 'template']
    uses, shown = {}, {}
    for t in templates:
        for n in t.walk():
            if 'data-use' in n.attrs:
                uses.setdefault(n.attrs['data-use'], []).append(t)
        if 'data-component' in t.attrs and 'data-screen' not in t.attrs:
            params = {m for n in t.walk() for m in re.findall(r'^\{([\w-]+)\??\}$', n.attrs.get('data-t', ''))}
            for p in t.attrs.get('data-platform', '').split():
                shown.setdefault(p, {})[t.attrs['data-component']] = params
    for name in sorted(COMPONENTS):
        n = len(uses.get(name, []))
        if n == 0 and uses:
            r.add('P2', 'component-unused', name, 'no screen uses it: use it or remove it')
        elif n == 1 and not any(has_structure(spec.get('node')) for spec in COMPONENTS[name].values()):
            r.add('P2', 'component-used-once', name, 'used in one place only and with no structure of its own (a symbol or drawing, a title and a text, or a control with them): draw it on its screen')
    near = {}
    for t in templates:
        for n in t.walk():
            if 'data-use' not in n.attrs:
                continue
            box = n.parent
            while box is not None and box is not t and box.parent is not None and not any('data-use' in x.attrs and x is not n for x in box.walk()):
                box = box.parent
            beside = {x.attrs['data-use'] for x in box.children if x.tag and 'data-use' in x.attrs} | {x.attrs['data-use'] for k in box.children if k.tag for x in k.children if x.tag and 'data-use' in x.attrs}
            near.setdefault(n.attrs['data-use'], []).append(beside - {n.attrs['data-use']})
    bare = {name for name in COMPONENTS if not any(has_structure(spec.get('node')) or any(interactive(x) for x in spec['node'].walk()) for spec in COMPONENTS[name].values() if spec.get('node') is not None)}
    cut = {tuple(sorted((name, other))) for name in bare & set(near) if len(near[name]) > 1 for other in set.intersection(*near[name]) & bare}
    for a, b in sorted(cut):
        r.add('P2', 'component-is-fragment', '%s, %s' % (a, b), 'one is never used without the other beside it: they are one component, with what some places leave out as optional parts ({name?}, data-if)')
    pairs = {}
    for p, comps in shown.items():
        names = sorted(comps)
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                nested = any(u.attrs.get('data-component') in (a, b) for x in (a, b) for u in uses.get(x, []))
                common = (comps[a] & comps[b]) - {'title', 'subtitle', 'sub', 'text', 'detail', 'label', 'value', 'body'}
                told = any(b_ in spec.get('avoid', '') for a_, b_ in ((a, b), (b, a)) for spec in COMPONENTS.get(a_, {}).values())
                if len(common) >= 2 and not nested and not told:
                    pairs.setdefault((a, b), set()).update(common)
    for (a, b), common in sorted(pairs.items()):
        r.add('P2', 'components-look-alike', '%s, %s' % (a, b), 'both show %s: make one component with a variant for each place, or say in data-avoid-when why they are two things' % ', '.join('{%s}' % x for x in sorted(common)))


def walk_expanded(tpl, platform, defined, params=None, seen=None):
    """Yield (node, resolved_params) for a template and every nested data-use product component (cycle-safe)."""
    params = params or {}
    seen = set() if seen is None else seen
    for n in tpl.walk():
        if any(re.findall(r'\{([a-z][\w-]*)\?\}', x.attrs.get('data-if', ''), re.I)[:1] and
               re.findall(r'\{([a-z][\w-]*)\?\}', x.attrs['data-if'], re.I)[0] not in params for x in [n] + list(ancestors(n))):
            continue
        yield n, params
        cname = n.attrs.get('data-use')
        if cname and cname not in seen:
            spec = (defined.get(cname) or {}).get(platform)
            if spec and spec.get('node') is not None:
                child_params = dict(params)
                for pair in n.attrs.get('data-with', '').split():
                    if ':' in pair:
                        k, v = pair.split(':', 1)
                        v = resolve_param(v, params)
                        if v:
                            child_params[k] = v
                yield from walk_expanded(spec['node'], platform, defined, child_params, seen | {cname})


def resolve_param(val, params):
    if val and val.startswith('{') and val.endswith('}'):
        return params.get(val[1:-1].rstrip('?'), '')
    return val or ''


def design_pages(design):
    """The pages that hold the design. options.html is what the person chose from, not the design."""
    return sorted(f for f in os.listdir(design) if f.endswith('.html') and f not in ('options.html', 'structure.html'))


def check_options(design, r):
    """options.html: at least three designs and three palettes, on the two or three main screens, really different."""
    path = os.path.join(design, 'options.html')
    cfg, templates = page_blocks(path)
    text, before = read_text(path), len(r.items)
    opt, screens, platforms = cfg.get('options') or {}, [x.get('id') for x in cfg.get('screens', [])], cfg.get('platforms') or ['ios']
    designs, palettes = opt.get('designs') or [], opt.get('palettes') or []
    if len(designs) < 3 or len(palettes) < 3:
        r.add('P1', 'options-too-few', path, '%d designs and %d palettes: offer at least three of each, so the person chooses by looking' % (len(designs), len(palettes)))
    if not 2 <= len(screens) <= 3:
        r.add('P2', 'options-screens', path, '%d screens: draw the two or three that decide the product, and the rest once one is chosen' % len(screens))
    left = re.findall(r'"\[[^"\]]+\]"', re.search(r'id="pd-config"[^>]*>(.*?)</script>', text, re.S).group(1)) if 'id="pd-config"' in text else []
    if left:
        r.add('P1', 'template-left-unfilled', path, '%d placeholder(s) of the template are still there (%s)' % (len(left), left[0]))
    shapes = {}
    for d in designs:
        for p in platforms:
            for sid in screens:
                t = next((t for t in templates if t.attrs.get('data-design') == d.get('id') and t.attrs.get('data-screen') == sid and p in t.attrs.get('data-platform', '').split()), None)
                block = re.search(r'<template(?=[^>]*data-design="%s")(?=[^>]*data-screen="%s")(?=[^>]*data-platform="[^"]*\b%s\b)[^>]*>(.*?)</template>' % (re.escape(str(d.get('id'))), re.escape(str(sid)), re.escape(p)), text, re.S)
                if t is None or not block or not block.group(1).strip():
                    r.add('P1', 'options-not-drawn', path, 'design %s has no drawing of "%s" on %s' % (d.get('id'), sid, p))
                elif sid == screens[0]:
                    shapes.setdefault((p, ' '.join(re.findall(r'<(\w+)', block.group(1)))), []).append(str(d.get('id')))
        if not all(d.get(k) for k in ('name', 'idea', 'wins', 'costs', 'for')):
            r.add('P2', 'options-unexplained', path, 'design %s: say its idea, what it wins, what it costs and for whom' % d.get('id'))
    for (p, _), same in shapes.items():
        if len(same) > 1:
            r.add('P1', 'options-same-structure', path, 'designs %s are one drawing with other values: they differ in what leads and how the rest is reached' % ' and '.join(same))
    names, seen = None, {}
    for q in palettes:
        light, dark = (q.get('colors') or {}).get('light') or {}, (q.get('colors') or {}).get('dark') or {}
        if not light or set(light) != set(dark):
            r.add('P1', 'options-palette-half', path, 'palette %s: the same colour names, with a value, in light and in dark' % q.get('id'))
        if names is not None and set(light) != names:
            r.add('P1', 'options-palette-names', path, 'palette %s has other colour names than the first: some designs would lose a colour' % q.get('id'))
        names = set(light) if names is None else names
        key = str(light.get('accent') or light.get('primary')).lower()
        if key != 'none' and key in seen:
            r.add('P1', 'options-same-palette', path, 'palettes %s and %s share their accent: they must read as different at a glance' % (seen[key], q.get('id')))
        seen[key] = q.get('id')
    css = os.path.join(design, 'options.css')
    fixed = [c for c in re.findall(r'#[0-9a-fA-F]{3,8}\b', re.sub(r'/\*.*?\*/', '', read_text(css), flags=re.S) if os.path.exists(css) else '') if c.lower() not in ('#fff', '#ffffff', '#000', '#000000') and not re.match(r'#(?:...0|......00)$', c)]
    fixed += re.findall(r'(?:fill|stroke|style)="[^"]*(#[0-9a-fA-F]{3,8})\b', ''.join(re.findall(r'<template.*?</template>', text, re.S)))
    if fixed:
        r.add('P1', 'options-colour-fixed', path, '%d colour(s) written by hand in the drawings (%s): use var(--color-…), or the palettes do not reach them' % (len(fixed), fixed[0]))
    if len(r.items) == before:
        r.passed.append('options.html: %d designs by %d palettes on %d screens' % (len(designs), len(palettes), len(screens)))


def inventory(design):
    """Markdown tables of every data-native, data-library and data-custom in the pages, per platform."""
    rows, lib_rows, custom, icons, uses = {}, {}, [], {}, {}
    defined = component_definitions(design)
    pages = design_pages(design)
    if not pages:
        print('no design pages in %s: the inventory is generated from them' % design)
        return 2
    for f in pages:
        cfg, templates = page_blocks(os.path.join(design, f))
        if cfg.get('kind') == 'system':
            continue
        gallery = {x.get('id') for x in cfg.get('screens', []) if x.get('system')}
        for t in [x for x in templates if x.attrs['data-screen'] not in gallery]:
            sid = cell(t.attrs['data-screen'], 60)
            for platform in t.attrs.get('data-platform', '?').split():
                for n, params in walk_expanded(t, platform, defined):
                    if n.attrs.get('data-use'):
                        cname = cell(n.attrs['data-use'], 60)
                        uses.setdefault(cname, {}).setdefault(platform, set()).add(sid)
                        for pt in (defined.get(n.attrs['data-use'], {}).get(platform) or {}).get('parts') or ():
                            uses.setdefault(cell(pt, 60), {}).setdefault(platform, set()).add(sid)
                    ic = resolve_param(n.attrs.get('data-icon'), params)
                    if ic and not ic.startswith('{'):
                        icons.setdefault(cell(ic, 40), {}).setdefault(platform, set()).add(sid)
                    if 'data-custom' in n.attrs:
                        custom.append((platform, cell(n.attrs.get('data-component', n.tag), 60), cell(n.attrs['data-custom'], 200), sid))
                    else:
                        if 'data-library' in n.attrs:
                            e = lib_rows.setdefault((platform, cell(n.attrs['data-library'])), {'n': 0, 'screens': set()})
                            e['n'] += 1
                            e['screens'].add(sid)
                        if 'data-native' in n.attrs:
                            doc = n.attrs.get('data-doc', '')
                            e = rows.setdefault((platform, cell(n.attrs['data-native'])), {'n': 0, 'screens': set(), 'doc': cell(doc) if doc.startswith('https://') else ''})
                            e['n'] += 1
                            e['screens'].add(sid)
    names = TECH_COLUMNS
    if defined or uses:
        print('### Product components\n\nEach is one reusable view (SwiftUI) or composable (Compose), built once and used on the screens listed.\n')
        print('| Component | Platform | Made of | Use it when | Not when | Used on |\n|---|---|---|---|---|---|')
        for comp in sorted(set(defined) | set(uses)):
            for p in sorted(set(defined.get(comp, {})) | set(uses.get(comp, {}))):
                made = cell(defined.get(comp, {}).get(p, {}).get('native', '') or 'not defined on the system page')
                spec = defined.get(comp, {}).get(p, {})
                print('| `%s` | %s | %s | %s | %s | %s |' % (comp, names.get(p, p), made, cell(spec.get('when', ''), 160), cell(spec.get('avoid', ''), 160), ', '.join(sorted(uses.get(comp, {}).get(p, []))) or 'not used yet'))
        print()
    if lib_rows:
        print('### Library components\n\nReused from the product\'s own component library (SwiftUI package or Compose module).\n')
        print('| Library component | Platform | Uses | Screens |\n|---|---|---|---|')
        for (p, lib), e in sorted(lib_rows.items()):
            print('| `%s` | %s | %d | %s |' % (lib, names.get(p, p), e['n'], ', '.join(sorted(e['screens']))))
        print()
    for platform in sorted({k[0] for k in rows}):
        print('### %s\n\n| Native component | Uses | Screens | Documentation |\n|---|---|---|---|' % names.get(platform, platform))
        for (p, native), e in sorted(rows.items()):
            if p == platform:
                print('| `%s` | %d | %s | %s |' % (native, e['n'], ', '.join(sorted(e['screens'])), e['doc']))
        print()
    if icons:
        symbols = {}
        for source in (os.path.join(design, 'kit', 'icons.js'), os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'kit', 'icons.js')):
            if os.path.exists(source):
                symbols = {m[0]: (m[1], m[2]) for m in re.findall(r"^\s*'?([a-z0-9-]+)'?: \['([^']*)', '([^']*)'", read_text(source), re.M)}
                break
        print('### Symbols\n\n| Icon in the pages | SF Symbol | Material Symbol | Used on |\n|---|---|---|---|')
        for icon in sorted(icons):
            sf, material = symbols.get(icon, ('not in the kit', 'not in the kit'))
            used = '; '.join('%s: %s' % (names.get(p, p), ', '.join(sorted(s))) for p, s in sorted(icons[icon].items()))
            print('| `%s` | `%s` | `%s` | %s |' % (icon, sf, material, used))
        print()
    print('### Custom components\n')
    if not custom:
        print('None: every element is native.')
    for platform, comp, why, screen in custom:
        print('- **%s** (%s, screen `%s`): %s' % (comp, names.get(platform, platform), screen, why))
    return 0


PLATFORM_NAMES = TECH_COLUMNS
GENERATED = 'Generated from the design pages by `check_design.py <project> --write-notes`. Do not edit: change the page and run it again.'


def page_blocks(path):
    """A page's configuration and its screen templates."""
    tree = Tree()
    tree.feed(read_text(path))
    nodes = list(tree.root.walk())
    cfg = {}
    for n in nodes:
        if n.tag == 'script' and n.attrs.get('id') == 'pd-config':
            try:
                cfg = json.loads(n.text)
            except ValueError:
                cfg = {}
    return cfg, [n for n in nodes if n.tag == 'template' and 'data-screen' in n.attrs]


def screens_markdown(design):
    """SCREENS.md: for whoever builds the app, what each screen is natively and how to build it."""
    defined = component_definitions(design)
    product, out = '', []
    for f in design_pages(design):
        cfg, templates = page_blocks(os.path.join(design, f))
        if cfg.get('kind') == 'system' or not cfg.get('screens'):
            continue
        product = product or cfg.get('product', '')
        mine = [x for x in cfg['screens'] if not x.get('system')]
        titles = {x.get('id'): x.get('title') or x.get('id') for x in mine}
        reached = {}
        for x in mine:
            for t in x.get('touch') or []:
                if isinstance(t, dict) and t.get('to') in titles and t['to'] != x.get('id'):
                    reached.setdefault(t['to'], []).append(titles[x.get('id')])
        out.append('## The screens\n\n| Screen | Flow | Presented as | Reached from | States |\n|---|---|---|---|---|')
        for x in mine:
            out.append('| %s (`%s`) | %s | %s | %s | %s |' % (cell(titles[x.get('id')], 60), cell(x.get('id'), 40), cell(x.get('flow', ''), 40), cell(x.get('presentation', ''), 40),
                                                         ', '.join(sorted(set(cell(v, 40) for v in reached.get(x.get('id'), [])))) or ('on its own, outside the app' if x.get('presentation') in ('widget', 'system') or re.search(r'widget|complication', x.get('id', '')) else 'the app opens here' if x is mine[0] else x.get('from', '')), ', '.join(cell(v, 30) for v in x.get('states') or ['default'])))
        out.append('')
        for sc in mine:
            out.append('## %s (`%s`) · %s\n' % (cell(sc.get('title') or sc.get('id'), 80), cell(sc.get('id'), 60), f))
            if sc.get('what'):
                out.append('%s\n' % prose(sc['what'], 400))
            only = sc.get('statesOn') or {}
            out.append('**States:** %s\n' % ', '.join(cell(s, 40) + (' (only %s)' % ', '.join(PLATFORM_NAMES.get(p, p) for p in only[s]) if s in only else '') for s in (sc.get('states') or ['default'])))
            if sc.get('platforms'):
                out.append('**Only on:** %s\n' % ', '.join(PLATFORM_NAMES.get(p, p) for p in sc['platforms']))
            if sc.get('presentation'):
                out.append('**Presented as:** %s\n' % cell(sc['presentation'], 60))
            touches = [t for t in sc.get('touch') or [] if isinstance(t, dict)]
            if sc.get('rules'):
                out += ['**Rules:**\n'] + ['- ' + prose(x, 300) for x in sc['rules']] + ['']
            if touches:
                out.append('**When touched:**\n')
                out += ['- %s → %s%s' % (prose(t.get('do'), 200), prose(t.get('then'), 300), ' (%s)' % cell(titles[t['to']], 60) if t.get('to') in titles else '') for t in touches]
                out.append('')
            for p in [x for x in cfg.get('platforms', []) if on_platform(sc, x)]:
                tpl = next((t for t in templates if t.attrs['data-screen'] == sc.get('id') and p in t.attrs.get('data-platform', '').split()), None)
                note = (sc.get('notes') or {}).get(p) or {}
                natives, libs, own = set(), set(), set()
                for n, _ in (walk_expanded(tpl, p, defined) if tpl else []):
                    if n.tag != 'template' and n.attrs.get('data-native'):
                        natives.add(cell(n.attrs['data-native']))
                    if n.tag != 'template' and n.attrs.get('data-library'):
                        libs.add(cell(n.attrs['data-library']))
                    if n.attrs.get('data-use'):
                        own.add(cell(n.attrs['data-use'], 60))
                out.append('### %s\n' % PLATFORM_NAMES.get(p, p))
                out.append('- **Structure:** %s' % (prose(note.get('structure'), 400) if note.get('structure') else '_not written_'))
                out.append('- **Native components:** %s' % (', '.join('`%s`' % x for x in sorted(natives)) or ('_no template for this platform_' if tpl is None else '_none named_')))
                if libs:
                    out.append('- **Library components:** %s' % ', '.join('`%s`' % x for x in sorted(libs)))
                if own:
                    out.append('- **Product components** (in COMPONENTS.md): %s' % ', '.join('`%s`' % x for x in sorted(own)))
                tips = [prose(t, 400) for t in (note.get('tips') or [])]
                out.append('- **Tips for building it:**' + ('' if tips else ' _none written_'))
                out += ['  - %s' % t for t in tips]
                out.append('')
    head = ['# %s: screen by screen' % (cell(product, 80) or 'The product'), '', GENERATED, '',
            '> The pages are a visual guide. Build each screen with the native structure and components named here, never by',
            '> copying the drawing; where the system draws something differently, the system is right.', '']
    return '\n'.join(head + out) + '\n'


def spec_json(design):
    """Machine-readable single source of truth (design.spec.json) for coding agents."""
    import tokens as T
    one = os.path.join(design, 'design.html')
    cfg, tlist = page_blocks(one) if os.path.exists(one) else ({}, [])
    platforms = cfg.get('platforms') or []
    templates = {}
    for n in tlist:
        for p in n.attrs.get('data-platform', '').split():
            templates[(n.attrs['data-screen'], p)] = n
    palette_data = {}
    pal_path = os.path.join(design, 'PALETTE.md')
    if os.path.exists(pal_path):
        try:
            tk, _, _ = T.load(pal_path)
            colors = {}
            for mode in T.modes_present(tk):
                colors[mode] = dict(T.mode_colors(tk, mode))
            palette_data = {
                'colors': colors,
                'roles': (tk.get('colors') or {}).get('roles') or {},
                'typography': tk.get('typography') or {},
                'rounded': tk.get('rounded') or {},
                'spacing': tk.get('spacing') or {},
                'motion': tk.get('motion') or {},
            }
        except (ValueError, OSError):
            palette_data = {}
    defs = component_definitions(design)
    components = {}
    for cname, per_plat in sorted(defs.items()):
        components[cname] = {
            p: {
                'native': info.get('native', ''),
                'level': info.get('level', ''),
                'parts': list(info.get('parts') or []),
                'params': sorted(info.get('params', set())),
                'optionalParams': sorted(info.get('optional', set())),
                'useWhen': info.get('when', ''),
                'avoidWhen': info.get('avoid', ''),
            }
            for p, info in sorted(per_plat.items())
        }
    icons_map = {}
    icons_js = os.path.join(design, 'kit', 'icons.js')
    if not os.path.exists(icons_js):
        icons_js = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'kit', 'icons.js')
    if os.path.exists(icons_js):
        for m in re.finditer(r"['\"]?([a-z0-9-]+)['\"]?\s*:\s*\[\s*'([^']+)'\s*,\s*'([^']+)'", read_text(icons_js)):
            icons_map[m.group(1)] = (m.group(2), m.group(3))
    flows = {}
    screens_out = []
    app_screens = [sc for sc in (cfg.get('screens') or []) if not sc.get('system')]
    for sc in app_screens:
        sid = sc.get('id', '')
        flow_name = sc.get('flow') or 'main'
        flows.setdefault(flow_name, []).append(sid)
        per_platform = {}
        for p in [x for x in platforms if on_platform(sc, x)]:
            tpl = templates.get((sid, p))
            natives, libs, own, syms = set(), set(), set(), set()
            if tpl is not None:
                for n, params in walk_expanded(tpl, p, defs):
                    if 'data-native' in n.attrs:
                        natives.add(n.attrs['data-native'])
                    if 'data-library' in n.attrs:
                        libs.add(n.attrs['data-library'])
                    if 'data-use' in n.attrs:
                        own.add(n.attrs['data-use'])
                    elif 'data-component' in n.attrs:
                        own.add(n.attrs['data-component'])
                    ic = resolve_param(n.attrs.get('data-icon', ''), params)
                    if ic and ic in icons_map:
                        syms.add(icons_map[ic][1] if p == 'android' else icons_map[ic][0])
            note = (sc.get('notes') or {}).get(p) or {}
            per_platform[p] = {
                'states': states_on(sc, p),
                'structure': note.get('structure', ''),
                'tips': list(note.get('tips') or []),
                'nativeComponents': sorted(natives),
                'libraryComponents': sorted(libs),
                'productComponents': sorted(own),
                'symbols': sorted(syms),
            }
        screens_out.append({
            'id': sid,
            'title': sc.get('title') or sid,
            'flow': flow_name,
            'presentation': sc.get('presentation', ''),
            'states': list(sc.get('states') or ['default']),
            'what': sc.get('what', ''),
            'rules': list(sc.get('rules') or []),
            'touch': list(sc.get('touch') or []),
            'platforms': per_platform,
        })
    spec = {
        'schemaVersion': '1.0',
        'generatedBy': 'native-app-designer',
        'product': cfg.get('product') or '',
        'platforms': platforms,
        'languages': cfg.get('languages') or [],
        **({'appearance': cfg['appearance']} if cfg.get('appearance') in ('light', 'dark') else {}),
        'start': cfg.get('start') or (app_screens[0].get('id', '') if app_screens else ''),
        'devices': cfg.get('devices') or {},
        'flows': flows,
        'screens': screens_out,
        'components': components,
        'tokens': palette_data,
    }
    if cfg.get('menuBar'):
        spec['menuBar'] = cfg['menuBar']
    return json.dumps(spec, indent=2, ensure_ascii=False) + '\n'


def write_notes(design):
    import contextlib
    import io
    import tokens
    if not design_pages(design):
        print('no design pages in %s: the notes are generated from them' % design)
        return 2
    tokens.write_inside(design, os.path.join(design, 'SCREENS.md'), screens_markdown(design))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        inventory(design)
    tokens.write_inside(design, os.path.join(design, 'COMPONENTS.md'), '# Components\n\n%s\n\nWhat the app is built from: the product\'s own components, each one reusable view or composable built once, then the\nplatform\'s native components the pages use.\n\n%s' % (GENERATED, buf.getvalue()))
    tokens.write_inside(design, os.path.join(design, 'design.spec.json'), spec_json(design))
    print('wrote %s, %s and %s' % (os.path.join(design, 'SCREENS.md'), os.path.join(design, 'COMPONENTS.md'), os.path.join(design, 'design.spec.json')))
    return 0


def expected_notes(design, cache=None):
    """What --write-notes would write, without writing it: compared by content, since a copy changes every date."""
    if cache is None:
        cache = {}
    if design not in cache:
        import contextlib
        import io
        import tokens
        out, real = {}, tokens.write_inside
        tokens.write_inside = lambda root, path, data: out.__setitem__(os.path.basename(path), data if isinstance(data, str) else data.decode('utf-8'))
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                write_notes(design)
        finally:
            tokens.write_inside = real
        cache[design] = out
    return cache[design]


def ancestors(n):
    while n.parent is not None:
        n = n.parent
        yield n


def main(argv):
    if not argv or '-h' in argv or '--help' in argv:
        print(__doc__)
        return 0 if argv else 2
    REPEATS.clear()
    LOOSE.clear()
    folder_override = None
    positional = []
    i = 0
    while i < len(argv):
        if argv[i] in ('--folder', '--design'):
            if i + 1 >= len(argv):
                print('error: %s needs a folder name' % argv[i])
                return 2
            folder_override = argv[i + 1]
            i += 2
        elif argv[i] in ('--inventory', '--write-notes', '--no-write'):
            i += 1
        elif argv[i].startswith('-'):
            print('error: unknown option %s' % argv[i])
            return 2
        else:
            positional.append(argv[i])
            i += 1
    if len(positional) != 1:
        print(__doc__)
        return 2
    project = positional[0]
    if folder_override:
        design = os.path.join(project, folder_override)
    else:
        docs_design = os.path.join(project, 'docs', 'design')
        legacy_design = os.path.join(project, 'native-app-designer')
        design = docs_design if os.path.isdir(docs_design) else (legacy_design if os.path.isdir(legacy_design) else docs_design)
    if '--inventory' in argv:
        return inventory(design) if os.path.isdir(design) else 2
    if '--write-notes' in argv and (not os.path.isdir(design) or write_notes(design)):
        return 2
    r = Report()
    check_product(os.path.join(design, 'PRODUCT.md'), r)
    for name in ('README.md', 'PRODUCT.md', 'REQUIREMENTS.md', 'REVIEW.md'):
        check_placeholders(os.path.join(design, name), r)
    readme = os.path.join(design, 'README.md')
    for m in re.finditer(r'^\|\s*`([\w.\-]+\.(?:md|html|json))`\s*\|(.*)\|\s*$', read_text(readme) if os.path.exists(readme) else '', re.M):
        cells = [x.strip().lower() for x in m.group(2).split('|')]
        if len(cells) > 1 and re.match(r'(agreed|in progress|waiting|assumed|reopened)', cells[1]) and not os.path.exists(os.path.join(design, m.group(1))):
            r.add('P1', 'document-missing', readme, '%s is "%s" here and the file does not exist: say so to the person, rebuild it from the other documents, mark it assumed and wait for their yes' % (m.group(1), cells[1]))
    palette = os.path.join(design, 'PALETTE.md')
    if os.path.exists(palette):
        prose = re.sub(r'\A---\n.*?\n---\n', '', read_text(palette), flags=re.S)
        left = re.findall(r'^\[[^\]]{30,}\](?!\()|^- (?:Do|Don.t) \[a rule', prose, re.M)
        if left:
            r.add('P2', 'template-left-unfilled', palette, '%d section(s) still hold the template\'s own text: write each in one or two lines, or take the section out' % len(left))
    product = os.path.join(design, 'REQUIREMENTS.md')
    if os.path.exists(os.path.join(design, 'PRODUCT.md')):
        check_requirements(product, r)
    one = os.path.join(design, 'design.html')
    cfg = page_blocks(one)[0] if os.path.exists(one) else {}
    structure = {}
    platforms = cfg.get('platforms') or first_version_platforms(product)
    if cfg:
        check_graph(cfg, 'design.html', r)
    if not platforms and technical_table(product) is not None:
        r.add('P1', 'technical-requirements-empty', product, 'no platform is marked in the row «In the first version»: where the product runs is settled before the structure')
    check_technical(product, platforms, r)
    design_md = os.path.join(design, 'PALETTE.md')
    if os.path.exists(design_md):
        import io
        import contextlib
        import tokens
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = tokens.check(design_md, platforms)
        for line in buf.getvalue().splitlines():
            if line.startswith('ERROR'):
                r.add('P1', 'tokens', 'PALETTE.md', line[5:].strip())
            elif line.startswith('WARN'):
                r.add('P2', 'tokens', 'PALETTE.md', line[4:].strip())
        css = os.path.join(design, 'kit', 'tokens.css')
        if not os.path.exists(css):
            r.add('P1', 'tokens-css-missing', css, 'generate it: kit.py palette %s' % design)
        else:
            try:
                fresh = tokens.css(tokens.load(design_md)[0])
            except (ValueError, OSError):
                fresh = None
            if fresh is not None and fresh.strip() != read_text(css).strip():
                r.add('P1', 'tokens-css-stale', css, 'kit/tokens.css is not what PALETTE.md generates: run kit.py palette again')
        if code == 0:
            r.passed.append('PALETTE.md: tokens valid, every contrast pair passes')
    else:
        r.add('P2', 'no-palette', design_md, 'no PALETTE.md yet: the system stage writes it')
    pages = design_pages(design) if os.path.isdir(design) else []
    if os.path.exists(os.path.join(design, 'options.html')):
        check_options(design, r)
    COMPONENTS.update(component_definitions(design) if os.path.isdir(design) else {})
    for f in pages:
        check_page(os.path.join(design, f), structure, r)
    flows = pages
    for f in pages:
        if f != 'design.html':
            r.add('P2', 'extra-page', os.path.join(design, f), 'the design is one file, design.html: move these screens there (kit.py design)')
    for generated in ('SCREENS.md', 'COMPONENTS.md'):
        target = os.path.join(design, generated)
        if flows and not os.path.exists(target):
            r.add('P1', 'notes-not-written', target, '%s is missing: write it from the pages with check_design.py <project> --write-notes' % generated)
        elif flows and expected_notes(design).get(generated, '').strip() != read_text(target).strip():
            r.add('P1', 'notes-stale', target, '%s is not what design.html generates: run check_design.py <project> --write-notes again' % generated)
    spec_target = os.path.join(design, 'design.spec.json')
    if flows and not os.path.exists(spec_target):
        r.add('P2', 'spec-not-written', spec_target, 'design.spec.json is missing: generate the machine-readable agent contract with check_design.py <project> --write-notes')
    elif flows and expected_notes(design).get('design.spec.json', '').strip() != read_text(spec_target).strip():
        r.add('P2', 'spec-stale', spec_target, 'design.spec.json is not what design.html generates: run check_design.py <project> --write-notes again')
    if os.path.exists(os.path.join(design, 'DESIGN.md')) and not os.path.exists(os.path.join(design, 'PALETTE.md')):
        r.add('P1', 'palette-renamed', os.path.join(design, 'DESIGN.md'), 'the tokens file is called PALETTE.md: rename it (DESIGN.md is a name projects use for a file of their own)')
    for (page, made), found in sorted(LOOSE.items(), key=lambda x: -len(x[1])):
        if len(found) == 1 and (sum(k.startswith('part:') for k in made) > 1 or len(made) > 7):
            continue
        where = sorted({f[1] for f in found})
        r.add('P2', 'block-not-component', '%s › %s' % (page, ', '.join(where[:4])), '%s is drawn by hand at line %s (%s)%s: a structure that is, or could be, on more screens is a component. Define it as a <template data-component> with what varies as parameters, or say why it is only of this screen'
              % (', '.join(sorted({f[3] for f in found})[:3]), ', '.join(str(f[2]) for f in found[:5]), ' + '.join(k.replace('part:', '') for k in made[:7]), ', the same structure in %d places' % len(found) if len(found) > 1 else ''))
    for entry in REPEATS.values():
        if entry['n'] >= 3 and len(entry['screens']) >= 2:
            r.add('P1', 'repeated-composition', ', '.join(sorted(entry['screens'])[:3]), 'the same composition, %s, is drawn by hand %d times across %d screens: extract the smallest piece that repeats, never the section around it, as a <template data-component> and reuse it with data-use' % (entry['sample'], entry['n'], len(entry['screens'])))
        elif entry['n'] >= 4:
            r.add('P2', 'repeated-composition', ', '.join(sorted(entry['screens'])[:3]), 'the same composition, %s, is drawn by hand %d times on one screen: consider extracting it as a modular <template data-component> with data-use' % (entry['sample'], entry['n']))
    component_set(design, r)
    if COMPONENTS:
        r.passed.append('product components: %s' % ', '.join(sorted(COMPONENTS)))
    if pages and not os.path.exists(os.path.join(design, 'kit', 'pd.js')):
        r.add('P0', 'kit-missing', design, 'the pages need %s: run kit.py install %s' % (os.path.join(design, 'kit'), design))
    if flows and not os.path.exists(os.path.join(design, 'REVIEW.md')):
        r.add('P2', 'no-review-log', design, 'no REVIEW.md yet: the review writes what it found, waived and could not check')
    r.not_run = ['overlap, cut text, touch-target sizes, contrast as drawn, bars that do not fit: run each page\'s audit in a browser',
                 'how the design looks, reading order and whether each label says the right thing: look and read']
    order = {'P0': 0, 'P1': 1, 'P2': 2, 'P3': 3}
    r.waive(cfg.get('waivers') or [])
    r.items.sort(key=lambda i: (order[i['severity']], i['check'], i['where']))
    counts = {k: sum(1 for i in r.items if i['severity'] == k) for k in order}
    waiting = not pages and bool(r.blocking()) and all(i['check'] in ('product-open', 'requirements-open', 'technical-requirement-missing') for i in r.blocking())
    verdict = 'WAITING' if waiting else 'FAIL' if r.blocking() else 'PASS'
    if '--json' in argv:
        print(json.dumps({'pass': not r.blocking(), 'verdict': verdict, 'counts': counts, 'findings': r.items, 'waived': r.waived, 'passed': r.passed, 'notRun': r.not_run}, indent=1, ensure_ascii=False))
    else:
        for i in r.items:
            print('%-3s %-26s %s\n    %s' % (i['severity'], i['check'], i['where'], i['detail']))
        for p in r.passed:
            print('ok  ' + p)
        for n in r.not_run:
            print('NOT RUN  ' + n)
        for i in r.waived:
            print('waived  %s  %s  (%s)' % (i['check'], i['where'], i['why']))
        if waiting:
            print('nothing is drawn yet and the open sections wait for the person: a right place to stop')
        print('CHECK: %s  (P0 %d, P1 %d, P2 %d, P3 %d)' % (verdict, counts['P0'], counts['P1'], counts['P2'], counts['P3']))
    return 1 if verdict == 'FAIL' else 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, OSError, RecursionError) as e:
        print('error: %s' % e)
        sys.exit(2)
