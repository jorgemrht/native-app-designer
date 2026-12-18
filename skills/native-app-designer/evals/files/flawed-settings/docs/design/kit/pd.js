/* native-app-designer kit · the page's shell: controls, device frames, languages, text sizes, annotations and the audit.
   One classic script, no library, no network request; it works from file://. Read references/html-kit.md before using it. */
(function () {
  'use strict';
  var KIT = '1.0.0';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var json = function (id) { var el = document.getElementById(id); try { return el ? JSON.parse(el.textContent) : {}; } catch (e) { console.error('pd: #' + id + ' is not valid JSON', e); return {}; } };
  var cfg = json('pd-config'), strings = json('pd-strings'), DATA = window.PD_DATA || {};

  var DEVICES = DATA.devices || {
    ios: [
      ['iphone-17e', 'iPhone 17e', 390, 844],
      ['iphone-18', 'iPhone 18', 402, 874],
      ['iphone-18-pro', 'iPhone 18 Pro', 402, 874],
      ['iphone-air', 'iPhone Air', 420, 912],
      ['iphone-18-pro-max', 'iPhone 18 Pro Max', 440, 956],
      ['iphone-duo-closed', 'iPhone Duo (closed)', 466, 678],
      ['iphone-duo-open', 'iPhone Duo (open)', 951, 669],
      ['ipad-mini', 'iPad mini', 744, 1133],
      ['ipad-11', 'iPad 11″', 820, 1180]
    ],
    ipados: [['ipad-mini', 'iPad mini', 744, 1133], ['ipad-11', 'iPad 11″', 820, 1180], ['ipad-11-landscape', 'iPad, landscape', 1180, 820], ['ipad-13-landscape', 'iPad Pro 13″, landscape', 1376, 1032]],
    macos: [['mac-small', 'Window 900 × 600', 900, 600], ['mac-medium', 'Window 1200 × 760', 1200, 760], ['mac-large', 'Window 1512 × 900', 1512, 900]],
    android: [['compact', 'Phone 412 × 915', 412, 915], ['medium', 'Medium 673 × 841', 673, 841], ['foldable-open', 'Foldable, book 840 × 740', 840, 740], ['foldable-tabletop', 'Foldable, tabletop 840 × 740', 840, 740], ['expanded', 'Expanded 960 × 640', 960, 640], ['large', 'Large 1280 × 800', 1280, 800]]
  };
  /* [top, bottom, trailing] safe-area insets in points, measured on the iOS 27 simulators (assets/data/apple-measures.json, 2026-12-01).
     A device that is not here keeps the frame's approximation. The Duo's outer screen has a trailing column for the sensors. */
  var SAFE = {"iphone-17e": [47, 34, 0], "iphone-18": [62, 34, 0], "iphone-18-pro": [62, 34, 0], "iphone-air": [68, 34, 0], "iphone-18-pro-max": [62, 34, 0], "iphone-duo-closed": [0, 34, 84], "ipad-11": [32, 20, 0], "ipad-mini": [32, 20, 0]};
  var DEFAULT_DEVICE = { ios: 'iphone-18-pro', ipados: 'ipad-11', macos: 'mac-medium', android: 'compact' };
  var PLATFORM_NAME = { ios: 'iOS', ipados: 'iPadOS', macos: 'macOS', android: 'Android' };
  var APPLE_SIZES = ['xSmall', 'Small', 'Medium', 'Large', 'xLarge', 'xxLarge', 'xxxLarge', 'AX1', 'AX2', 'AX3', 'AX4', 'AX5'];
  var ANDROID_SCALES = ['0.85', '1', '1.15', '1.3', '1.5', '1.8', '2'];
  var RTL = ['ar', 'he', 'fa', 'ur'];
  /* [the platform's default control size, its minimum]: under the default is P2, under the minimum P1 (HIG Accessibility; Android 48 dp) */
  var MIN_HIT = { ios: [44, 28], ipados: [44, 28], android: [48, 48], macos: [20, 20] };

  var platforms = cfg.platforms && cfg.platforms.length ? cfg.platforms : ['ios'];
  var screens = cfg.screens || [];
  var languages = (cfg.languages && cfg.languages.length ? cfg.languages : Object.keys(strings)).slice();
  if (!languages.length) languages = ['en'];
  var templates = $$('template[data-screen]');
  /* Product components: each defined once per platform (on the system page, as <template data-component>) and published
     to components.js by kit.py components. A screen uses one with data-use; the kit puts the definition in its place. */
  var DEFS = {};
  $$('template[data-component]').forEach(function (t) {
    if (t.hasAttribute('data-screen')) return;
    (t.getAttribute('data-platform') || '').split(/\s+/).forEach(function (p) { if (p) (DEFS[t.getAttribute('data-component')] = DEFS[t.getAttribute('data-component')] || {})[p] = t.innerHTML; });
  });
  Object.keys(window.PD_COMPONENTS || {}).forEach(function (name) { if (!DEFS[name]) DEFS[name] = window.PD_COMPONENTS[name]; });
  function expand(root, platform, depth) {
    var uses = $$('[data-use]', root); if (!uses.length || (depth || 0) > 6) return;
    uses.forEach(function (el) {
      var name = el.getAttribute('data-use'), def = DEFS[name] && DEFS[name][platform];
      if (!def) { el.removeAttribute('data-use'); el.setAttribute('data-missing-component', name); el.textContent = '⟦no component “' + name + '” for ' + platform + '⟧'; return; }
      var args = {}; (el.getAttribute('data-with') || '').split(/\s+/).forEach(function (pair) { var i = pair.indexOf(':'); if (i > 0) args[pair.slice(0, i)] = pair.slice(i + 1); });
      var holder = document.createElement('div');
      holder.innerHTML = def.replace(/\{([a-z][\w-]*)\}/gi, function (m, k) { return Object.prototype.hasOwnProperty.call(args, k) ? esc(args[k]) : m; });
      var first = holder.firstElementChild;
      if (first) {
        first.setAttribute('data-component', name);
        ['data-state', 'data-not-state', 'data-min-width', 'data-max-width', 'data-go', 'data-go-state'].forEach(function (a) { if (el.hasAttribute(a)) first.setAttribute(a, el.getAttribute(a)); });
      }
      while (holder.firstChild) el.parentNode.insertBefore(holder.firstChild, el);
      el.remove();
    });
    expand(root, platform, (depth || 0) + 1);
  }

  var state = { p: platforms[0], d: '', o: 'portrait', a: 'auto', s: 'all', st: '', t: '', l: languages[0], c: 'standard', m: 'on', tr: 'on', an: 'off', z: '1', mn: '', n: 'on', v: 'screens', f: 'all', fm: 'previews', sm: 'focus', bt: 'off', bs: 'off', dwc: 'off', ool: 'off', ds: '1', dy: 'brand', cv: 'normal', kb: 'off', sa: 'off' };
  location.hash.replace(/^#/, '').split('&').forEach(function (kv) { var i = kv.indexOf('='); if (i > 0 && kv.slice(0, i) in state) state[kv.slice(0, i)] = decodeURIComponent(kv.slice(i + 1)); });

  function sizesFor(p) { return p === 'android' ? ANDROID_SCALES : p === 'macos' ? [] : APPLE_SIZES; }
  function defaultSize(p) { return p === 'android' ? '1' : p === 'macos' ? '' : 'Large'; }
  function devicesFor(p) { var all = DEVICES[p] || DEVICES.ios, pick = cfg.devices && cfg.devices[p]; return pick ? all.filter(function (d) { return pick.indexOf(d[0]) >= 0; }) : all; }
  function device(p, id) { var list = devicesFor(p); return list.filter(function (d) { return d[0] === id; })[0] || list.filter(function (d) { return d[0] === DEFAULT_DEVICE[p]; })[0] || list[0]; }
  /* One page holds everything: the System view (the palette's tables and the sheets marked "system": true, where each
     product component is shown in its states) and the Screens view (the product's screens, each with its flow). */
  var legacySystem = cfg.kind === 'system';
  function isSystem(s) { return legacySystem || !!s.system; }
  function flows() { var out = ['all']; screens.forEach(function (s) { if (!isSystem(s) && s.flow && out.indexOf(s.flow) < 0) out.push(s.flow); }); return out; }
  function inView() { return screens.filter(function (s) { return (state.v === 'system') === isSystem(s) && (state.v === 'system' || state.f === 'all' || (s.flow || '') === state.f); }); }
  function statesFor(screenId) {
    var list = [];
    inView().forEach(function (s) { if (screenId === 'all' || s.id === screenId) (s.states || ['default']).forEach(function (x) { if (list.indexOf(x) < 0) list.push(x); }); });
    return list.length ? list : ['default'];
  }
  function activePlatform() { return state.p === 'compare' ? platforms[0] : state.p; }
  function normalise() {
    if (state.p !== 'compare' && platforms.indexOf(state.p) < 0) state.p = platforms[0];
    if (state.p === 'compare' && platforms.length < 2) state.p = platforms[0];
    var ap = activePlatform();
    state.d = device(ap, state.d)[0];
    if (sizesFor(ap).indexOf(state.t) < 0) state.t = defaultSize(ap);
    if (['screens', 'flow', 'components', 'palette', 'system'].indexOf(state.v) < 0) state.v = 'screens';
    if (state.v === 'system') state.v = 'palette';
    if (state.v === 'palette' && !screens.some(isSystem) && !document.querySelector('section.pd-sys')) state.v = 'screens';
    if (state.v === 'screens' && !screens.some(function (s) { return !isSystem(s); })) state.v = 'palette';
    if (['previews', 'matrix', 'cards'].indexOf(state.fm) < 0) state.fm = 'previews';
    if (['focus', 'gallery'].indexOf(state.sm) < 0) state.sm = 'focus';
    if (['portrait', 'landscape'].indexOf(state.o) < 0) state.o = 'portrait';
    if (['normal', 'protanopia', 'deuteranopia', 'tritanopia', 'grayscale'].indexOf(state.cv) < 0) state.cv = 'normal';
    if (['brand', 'teal', 'blue', 'amber'].indexOf(state.dy) < 0) state.dy = 'brand';
    if (['0.9', '1', '1.1', '1.2'].indexOf(state.ds) < 0) state.ds = '1';
    if (flows().indexOf(state.f) < 0) state.f = 'all';
    if (state.s !== 'all' && !inView().some(function (s) { return s.id === state.s; })) state.s = 'all';
    if (statesFor(state.s).indexOf(state.st) < 0) state.st = statesFor(state.s)[0];
    if (languages.concat(['long', 'rtl']).indexOf(state.l) < 0) state.l = languages[0];
    if (ap !== 'macos' || !cfg.menuBar || (state.mn !== '' && !cfg.menuBar[+state.mn])) state.mn = '';
  }

  /* ------------------------------------------------------------------------------------------------ languages */
  function pseudoLong(s) { return String(s).replace(/[aeiouáéíóú]/gi, function (v) { return v + v; }); }
  function text(key, lang) {
    var base = languages[0], real = lang === 'long' || lang === 'rtl' ? base : lang;
    var value = (strings[real] && strings[real][key] != null) ? strings[real][key] : (strings[base] && strings[base][key] != null ? strings[base][key] : null);
    if (value == null) return '⟦' + key + '⟧';
    return lang === 'long' ? pseudoLong(value) : value;
  }
  function localise(root, lang) {
    $$('[data-t]', root).forEach(function (el) { el.textContent = text(el.getAttribute('data-t'), lang); });
    $$('[data-t-attr]', root).forEach(function (el) {
      el.getAttribute('data-t-attr').split(/\s+/).forEach(function (pair) { var i = pair.indexOf(':'); if (i > 0) el.setAttribute(pair.slice(0, i), text(pair.slice(i + 1), lang)); });
    });
  }

  /* --------------------------------------------------------------------------------------------------- frames */
  function typeVars(el, platform, size) {
    if (platform === 'android') { el.style.setProperty('--pd-font-scale', size || '1'); return; }
    if (platform === 'macos') return;
    var table = DATA.appleType && DATA.appleType.ios && DATA.appleType.ios.styles;
    if (!table) { el.style.setProperty('--pd-font-scale', String({ xSmall: .82, Small: .88, Medium: .94, Large: 1, xLarge: 1.12, xxLarge: 1.24, xxxLarge: 1.35, AX1: 1.65, AX2: 1.94, AX3: 2.35, AX4: 2.76, AX5: 3.12 }[size] || 1)); el.setAttribute('data-type-table', 'approximate'); return; }
    Object.keys(table).forEach(function (style) {
      var v = table[style].values && table[style].values[size]; if (!v) return;
      var name = style.replace(/[A-Z0-9]/g, function (c) { return '-' + c.toLowerCase(); });
      el.style.setProperty('--ios-' + name + '-size', v[0] + 'px'); el.style.setProperty('--ios-' + name + '-leading', v[1] + 'px');
    });
  }
  function systemColours(el, appearance, contrast) {
    var table = DATA.appleColors && DATA.appleColors.systemColors; if (!table) return;
    var key = appearance === 'dark' ? (contrast === 'increased' ? 'darkIncreasedContrast' : 'dark') : (contrast === 'increased' ? 'lightIncreasedContrast' : 'light');
    Object.keys(table).forEach(function (name) { var v = table[name][key]; if (v) el.style.setProperty('--sys-' + name, 'rgb(' + v.join(',') + ')'); });
  }
  function resolveAppearance(a) { return a === 'auto' ? (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light') : a; }
  var SYS_ICONS = '<span class="pd-sys" aria-hidden="true">' +
    '<svg viewBox="0 0 18 12"><rect x="0" y="7.5" width="3" height="4.5" rx="1"/><rect x="4.5" y="5" width="3" height="7" rx="1"/><rect x="9" y="2.5" width="3" height="9.5" rx="1"/><rect x="13.5" y="0" width="3" height="12" rx="1"/></svg>' +
    '<svg viewBox="0 0 16 12"><path d="M8 9.6a1.4 1.4 0 1 1 0 2.8 1.4 1.4 0 0 1 0-2.8zm-3.4-2.1a5 5 0 0 1 6.8 0l-1.1 1.1a3.4 3.4 0 0 0-4.6 0L4.6 7.5zm-2.4-2.4a8.4 8.4 0 0 1 11.6 0l-1.1 1.1a6.8 6.8 0 0 0-9.4 0L2.2 5.1zm-2.2-2.3a11.8 11.8 0 0 1 16 0l-1.1 1.1a10.2 10.2 0 0 0-13.8 0L0 2.8z"/></svg>' +
    '<svg viewBox="0 0 27 12"><rect x=".75" y=".75" width="22.5" height="10.5" rx="3" fill="none" stroke="currentColor" stroke-width="1.3" opacity=".45"/><rect x="2.6" y="2.6" width="18.8" height="6.8" rx="1.6"/><path d="M24.8 4v4a1.6 1.6 0 0 0 0-4z" opacity=".45"/></svg>' +
    '</span>';
  function chrome(platform, dev) {
    if (platform === 'macos') return { before: '', after: '' };
    var clock = '<span class="pd-clock">9:41</span>';
    if (platform === 'android') return { before: '<div class="pd-status pd-status-android" aria-hidden="true">' + clock + '<span class="pd-punch"></span>' + SYS_ICONS + '</div>', after: '<div class="pd-gesture" aria-hidden="true"></div>' };
    var island = platform === 'ios' && dev[0].indexOf('iphone-duo') !== 0 && dev[0] !== 'iphone-17e' ? '<span class="pd-island"></span>' : '';
    return { before: '<div class="pd-status pd-status-' + platform + '" aria-hidden="true">' + clock + island + SYS_ICONS + '</div>', after: '<div class="pd-home" aria-hidden="true"></div>' };
  }
  /* The Mac's menu bar, from "menuBar" in the configuration: titles always, one menu open when the Menu control says so.
     The system draws it; the design decides its commands, their names and their shortcuts. */
  function menuBar(c) {
    var menus = cfg.menuBar; if (c.p !== 'macos' || !menus || !menus.length) return null;
    var bar = document.createElement('div'); bar.className = 'pd-menubar'; bar.setAttribute('data-native', 'commands (CommandMenu, CommandGroup)');
    var html = '<span class="pd-menubar-apple" aria-hidden="true"></span>';
    menus.forEach(function (m, i) {
      var open = String(i) === c.mn;
      html += '<span class="pd-menubar-title' + (i === 0 ? ' app' : '') + (open ? ' open' : '') + '">' + esc(text(m.title, c.l));
      if (open && m.items && m.items.length) html += '<span class="pd-menubar-menu">' + m.items.map(function (it) {
        if (it === '-') return '<hr>';
        return '<span class="pd-menubar-item' + (it[2] === 'disabled' ? ' disabled' : '') + '"><span>' + esc(text(it[0], c.l)) + '</span>' + (it[1] ? '<kbd>' + esc(it[1]) + '</kbd>' : '') + '</span>';
      }).join('') + '</span>';
      html += '</span>';
    });
    bar.innerHTML = html; return bar;
  }
  /* What a builder needs beside the picture: which native structure the screen is, the native components it uses (read
     from the screen itself) and the tips written for it in the configuration. The same notes go to SCREENS.md. */
  function notes(screen, c, fig) {
    var n = screen.notes && screen.notes[c.p], box = document.createElement('div'), natives = {}, libs = {}, own = {}, list = function (o) { return Object.keys(o).sort().map(function (x) { return '<code>' + esc(x) + '</code>'; }).join(', '); };
    box.className = 'pd-notes';
    $$('.pd-content [data-native]', fig).forEach(function (el) { natives[el.getAttribute('data-native')] = 1; });
    $$('.pd-content [data-library]', fig).forEach(function (el) { libs[el.getAttribute('data-library')] = 1; });
    $$('.pd-content [data-component]', fig).forEach(function (el) { own[el.getAttribute('data-component')] = 1; });
    var title = function (id) { var t = screens.filter(function (s) { return s.id === id; })[0]; return t ? (t.title || t.id) : id; };
    var html = screen.what ? '<p>' + esc(screen.what) + '</p>' : '';
    if (screen.presentation) html += '<p><b>Presented as</b> ' + esc(screen.presentation) + '</p>';
    html += '<p><b>Structure</b> ' + (n && n.structure ? esc(n.structure) : '<span class="pd-note-missing">not written: say which native structure this screen is</span>') + '</p>';
    if (Object.keys(natives).length) html += '<p><b>Native components</b> ' + list(natives) + '</p>';
    if (Object.keys(libs).length) html += '<p><b>Library components</b> ' + list(libs) + '</p>';
    if (Object.keys(own).length) html += '<p><b>Product components</b> ' + list(own) + '</p>';
    html += n && n.tips && n.tips.length ? '<p><b>Tips for building it</b></p><ul>' + n.tips.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul>' : '<p class="pd-note-missing">No tips written for this screen.</p>';
    if (screen.touch && screen.touch.length) html += '<p><b>When touched</b></p><ul>' + screen.touch.map(function (t) { return '<li>' + esc(t['do'] || '') + ' → ' + esc(t.then || '') + (t.to && ['back', 'dismiss', 'system', 'end'].indexOf(t.to) < 0 ? ' <i>(' + esc(title(t.to)) + ')</i>' : '') + '</li>'; }).join('') + '</ul>';
    box.innerHTML = html; return box;
  }
  function frame(screen, c) {
    var dev = device(c.p, c.d), fig = document.createElement('figure');
    var isLand = c.p !== 'macos' && c.o === 'landscape' && dev[0].indexOf('landscape') < 0 && dev[2] < dev[3];
    var dw = isLand ? dev[3] : dev[2], dh = isLand ? dev[2] : dev[3];
    fig.className = 'pd-device pd-' + c.p;
    var lang = c.l === 'long' || c.l === 'rtl' ? languages[0] : c.l, rtl = c.l === 'rtl' || RTL.indexOf(lang.slice(0, 2)) >= 0;
    var attrs = {
      'data-platform': c.p, 'data-appearance': c.a, 'data-contrast': c.c, 'data-motion': c.m,
      'data-transparency': c.tr, 'data-text-size': c.t, 'data-device': dev[0], 'data-orientation': isLand ? 'landscape' : 'portrait',
      'data-screen-id': screen.id, 'data-state-id': c.st, dir: rtl ? 'rtl' : 'ltr', lang: lang,
      'data-bold-text': c.bt || 'off', 'data-button-shapes': c.bs || 'off',
      'data-diff-color': c.dwc || 'off', 'data-on-off-labels': c.ool || 'off',
      'data-cvd': c.cv || 'normal'
    };
    if (c.p === 'android') {
      attrs['data-dynamic-color'] = c.dy || 'brand';
      if (c.ds && c.ds !== '1') { attrs['data-display-scale'] = c.ds; fig.style.setProperty('--pd-display-scale', c.ds); }
    }
    Object.keys(attrs).forEach(function (k) { fig.setAttribute(k, attrs[k]); });
    fig.style.setProperty('--pd-w', dw + 'px'); fig.style.setProperty('--pd-h', dh + 'px');
    typeVars(fig, c.p, c.t); systemColours(fig, c.a, c.c);
    var tpl = templates.filter(function (t) { return t.getAttribute('data-screen') === screen.id && (t.getAttribute('data-platform') || '').split(/\s+/).indexOf(c.p) >= 0; })[0];
    var body = document.createElement('div');
    body.className = 'pd-screen ' + ({ ios: 'ios', ipados: 'ios ipados', macos: 'macos', android: 'md' }[c.p]);
    var ch = chrome(c.p, dev), sa = SAFE[dev[0]];
    if (sa) { body.style.setProperty('--safe-top', sa[0] + 'px'); body.style.setProperty('--safe-bottom', sa[1] + 'px'); body.style.setProperty('--safe-trailing', sa[2] + 'px'); }
    if (tpl) {
      if (tpl.getAttribute('data-class')) body.className += ' ' + tpl.getAttribute('data-class');
      var content = document.createElement('div'); content.className = 'pd-content'; content.appendChild(tpl.content.cloneNode(true));
      expand(content, c.p);
      $$('[data-state]', content).forEach(function (el) { if (el.getAttribute('data-state').split(/\s+/).indexOf(c.st) < 0) el.remove(); });
      $$('[data-not-state]', content).forEach(function (el) { if (el.getAttribute('data-not-state').split(/\s+/).indexOf(c.st) >= 0) el.remove(); });
      $$('[data-min-width]', content).forEach(function (el) { if (dw < +el.getAttribute('data-min-width')) el.remove(); });
      $$('[data-max-width]', content).forEach(function (el) { if (dw > +el.getAttribute('data-max-width')) el.remove(); });
      localise(content, c.l);
      /* data-go="screen-id" makes the page a prototype: a click shows that screen (data-go-state picks its state) */
      $$('[data-go]', content).forEach(function (el) {
        el.addEventListener('click', function (ev) { ev.preventDefault(); state.s = el.getAttribute('data-go'); state.f = 'all'; state.v = screens.some(function (s) { return s.id === state.s && isSystem(s); }) ? 'system' : 'screens'; if (el.getAttribute('data-go-state')) state.st = el.getAttribute('data-go-state'); render(); });
      });
      /* Make native controls interactive inside the live device preview */
      $$('[role="switch"], [role="checkbox"], .ios-toggle, .md-switch, .ios-check, .md-checkbox', content).forEach(function (el) {
        if (el.hasAttribute('data-go')) return;
        el.addEventListener('click', function () {
          var next = el.getAttribute('aria-checked') !== 'true';
          el.setAttribute('aria-checked', String(next));
        });
      });
      $$('.ios-seg, .md-seg, .ios-tabs, .md-nav, .ios-range-bar, .md-range-bar, .ios-variants, .md-variants, [role="tablist"]', content).forEach(function (grp) {
        var btns = $$('button, [role="tab"]', grp);
        btns.forEach(function (b) {
          if (b.hasAttribute('data-go')) return;
          b.addEventListener('click', function () {
            btns.forEach(function (o) { o.setAttribute('aria-selected', String(o === b)); });
          });
        });
      });
      $$('.md-chip, .ios-chip', content).forEach(function (ch) {
        if (ch.hasAttribute('data-go')) return;
        ch.addEventListener('click', function () {
          var parent = ch.parentElement;
          var siblings = parent ? $$('.md-chip, .ios-chip', parent) : [];
          if (siblings.length > 1 && !parent.hasAttribute('data-multi')) {
            siblings.forEach(function (o) { o.setAttribute('aria-selected', String(o === ch)); });
          } else {
            ch.setAttribute('aria-selected', String(ch.getAttribute('aria-selected') !== 'true'));
          }
        });
      });
      if (window.pdIcons) window.pdIcons.apply(content, c.p);
      body.innerHTML = ch.before; body.appendChild(content); body.insertAdjacentHTML('beforeend', ch.after);
      if (!c.mini && c.sa === 'on' && c.p !== 'macos') {
        body.insertAdjacentHTML('beforeend', '<div class="pd-safe-band pd-safe-top" aria-hidden="true">SAFE TOP</div><div class="pd-safe-band pd-safe-bottom" aria-hidden="true">SAFE BOTTOM</div>');
      }
      if (!c.mini && c.kb === 'on' && c.p !== 'macos') {
        var kbCls = c.p === 'android' ? 'pd-kb pd-kb-android' : 'pd-kb pd-kb-ios';
        var rows = [['q','w','e','r','t','y','u','i','o','p'], ['a','s','d','f','g','h','j','k','l'], ['⇧','z','x','c','v','b','n','m','⌫']];
        var kbHtml = '<div class="' + kbCls + '" aria-hidden="true">' +
          rows.map(function (r) { return '<div class="pd-kb-row">' + r.map(function (k) { return '<span class="pd-kb-key' + (k === '⇧' || k === '⌫' ? ' wide' : '') + '">' + k + '</span>'; }).join('') + '</div>'; }).join('') +
          '<div class="pd-kb-row"><span class="pd-kb-key wide">123</span><span class="pd-kb-key space">' + (c.p === 'android' ? 'Android Keyboard' : 'space') + '</span><span class="pd-kb-key done">Done</span></div></div>';
        body.insertAdjacentHTML('beforeend', kbHtml);
      }
    } else {
      body.innerHTML = '<p class="pd-missing">No design for “' + esc(screen.id) + '” on ' + esc(PLATFORM_NAME[c.p] || c.p) + '.</p>'; fig.setAttribute('data-missing', '');
    }
    var mb = menuBar(c); if (mb) fig.appendChild(mb);
    fig.appendChild(body);
    var cap = document.createElement('figcaption');
    cap.textContent = (screen.title || screen.id) + ' · ' + c.st + ' · ' + dev[1] + ' · ' + c.a + (c.t && c.t !== defaultSize(c.p) ? ' · text ' + c.t : '') + (c.l !== languages[0] ? ' · ' + c.l : '');
    if (!c.mini && !isSystem(screen) && screen.states && screen.states.length > 1) {
      var barSt = document.createElement('div'); barSt.className = 'pd-state-pills'; barSt.setAttribute('role', 'group'); barSt.setAttribute('aria-label', 'States for ' + (screen.title || screen.id));
      screen.states.forEach(function (stName) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'pd-state-pill' + stateKindClass(stName);
        b.textContent = stName; b.setAttribute('aria-pressed', String(c.st === stName));
        b.addEventListener('click', function () { screenStates[screen.id] = stName; render(); });
        barSt.appendChild(b);
      });
      fig.appendChild(barSt);
    }
    fig.appendChild(cap);
    if (c.n === 'on' && tpl && !isSystem(screen)) fig.appendChild(notes(screen, c, fig));
    return fig;
  }

  /* ------------------------------------------------------------------------------------------------- controls */
  var stage, focusWrap, topNav, topRight, subBar, drawerBody, drawerEl, drawerScrim, flowWrap, compWrap, legend, toastEl, toastTimer;
  var inspectorOpen = false, screenStates = {}, compFilter = 'product', compQuery = '';
  function stateKindClass(st) {
    var s = String(st || '').toLowerCase();
    if (/error|fail|invalid|denied|offline/.test(s)) return ' is-error';
    if (/load|sync|pending/.test(s)) return ' is-loading';
    if (/empty|zero/.test(s)) return ' is-empty';
    return '';
  }
  function toast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg; toastEl.classList.add('show');
    clearTimeout(toastTimer); toastTimer = setTimeout(function () { toastEl.classList.remove('show'); }, 2200);
  }
  function setInspector(open) {
    inspectorOpen = !!open;
    if (drawerEl) drawerEl.classList.toggle('open', inspectorOpen);
    if (drawerScrim) drawerScrim.classList.toggle('open', inspectorOpen);
    var btn = $('#pd-insp-btn'); if (btn) btn.setAttribute('aria-expanded', String(inspectorOpen));
  }
  var INSPECTOR_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 7h9M18 7h1M5 12h3M12 12h7M5 17h7M16 17h3"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="14" cy="17" r="2"/></svg>';
  var ROTATE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="3" width="12" height="18" rx="2.5"/><path d="M10 17h4"/></svg>';
  function makeSeg(key, options, onPick) {
    var group = document.createElement('span'); group.className = 'pd-seg'; group.setAttribute('role', 'group');
    options.forEach(function (o) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = o[1];
      b.setAttribute('aria-pressed', String((onPick ? o[2] : state[key] === o[0])));
      b.addEventListener('click', function () {
        if (onPick) { onPick(o[0]); return; }
        if (key === 'st') screenStates = {};
        state[key] = o[0]; render();
      });
      group.appendChild(b);
    });
    return group;
  }
  function makeSelect(label, key, options, onPick) {
    var sel = document.createElement('select'); sel.className = 'pd-select'; sel.setAttribute('aria-label', label);
    options.forEach(function (o) {
      var opt = document.createElement('option'); opt.value = o[0]; opt.textContent = o[1];
      if ((onPick ? o[2] : state[key] === o[0])) opt.selected = true;
      sel.appendChild(opt);
    });
    sel.addEventListener('change', function () {
      if (onPick) { onPick(sel.value); return; }
      if (key === 'st') screenStates = {};
      state[key] = sel.value; render();
    });
    return sel;
  }
  function drawerField(label, control) {
    var row = document.createElement('div'); row.className = 'pd-field-row';
    var l = document.createElement('label'); l.textContent = label; row.appendChild(l); row.appendChild(control);
    return row;
  }
  function controls() {
    if (state.v === 'system') state.v = 'palette';
    /* 1. Center primary 4-view navigation tabs */
    topNav.innerHTML = '';
    var views = [['screens', 'Screens'], ['flow', 'Flow'], ['components', 'Components']];
    if (document.querySelector('section.pd-sys') || screens.some(isSystem)) views.push(['palette', 'Palette']);
    views.forEach(function (v) {
      var b = document.createElement('button'); b.type = 'button'; b.setAttribute('role', 'tab');
      b.textContent = v[1]; b.setAttribute('aria-selected', String(state.v === v[0]));
      b.addEventListener('click', function () { state.v = v[0]; render(); });
      topNav.appendChild(b);
    });

    /* 2. Right compact controls (Platform + Compare + Device select + Appearance select + Inspector trigger) */
    topRight.innerHTML = '';
    if (platforms.length > 1) {
      var pOpts = platforms.map(function (p) { return [p, PLATFORM_NAME[p] || p]; });
      pOpts.push(['compare', 'Compare']);
      topRight.appendChild(makeSeg('p', pOpts));
    }
    var ap = activePlatform(), devs = devicesFor(ap);
    if (state.v === 'screens') topRight.appendChild(makeSeg('sm', [['focus', 'Focus'], ['gallery', 'Gallery']]));
    if (state.p !== 'compare' && devs.length > 1 && (state.v === 'screens' || state.v === 'flow')) topRight.appendChild(makeSelect('Device', 'd', devs.map(function (d) { return [d[0], d[1]]; })));
    if (ap !== 'macos' && (state.v === 'screens' || state.v === 'flow')) {
      var rot = document.createElement('button'); rot.type = 'button'; rot.className = 'pd-btn-studio pd-rot-btn' + (state.o === 'landscape' ? ' is-land' : '');
      rot.setAttribute('aria-pressed', String(state.o === 'landscape'));
      rot.title = state.o === 'landscape' ? 'Switch to Portrait' : 'Switch to Landscape';
      rot.innerHTML = ROTATE_ICON + '<span>' + (state.o === 'landscape' ? 'Landscape' : 'Portrait') + '</span>';
      rot.addEventListener('click', function () { state.o = state.o === 'landscape' ? 'portrait' : 'landscape'; render(); });
      topRight.appendChild(rot);
    }
    topRight.appendChild(makeSelect('Appearance', 'a', [['auto', 'Auto'], ['light', 'Light'], ['dark', 'Dark'], ['both', 'Light + Dark']]));
    var tog = document.createElement('button'); tog.type = 'button'; tog.id = 'pd-insp-btn'; tog.className = 'pd-btn-studio';
    tog.setAttribute('aria-expanded', String(inspectorOpen));
    tog.innerHTML = INSPECTOR_ICON + '<span>Inspector</span>';
    tog.addEventListener('click', function () { setInspector(!inspectorOpen); });
    topRight.appendChild(tog);

    /* 3. Contextual sub-bar per view (hidden in Screens Focus Studio to keep chrome minimal) */
    subBar.innerHTML = '';
    subBar.style.display = state.v === 'screens' ? 'none' : '';
    var leftG = document.createElement('div'); leftG.className = 'pd-subbar-group';
    var rightG = document.createElement('div'); rightG.className = 'pd-subbar-group';
    if (state.v === 'screens') {
      /* Focus Studio has its own clean screen rail & spec panel; no redundant subbar needed */
    } else if (state.v === 'flow') {
      leftG.appendChild(Object.assign(document.createElement('span'), { className: 'pd-subbar-label', textContent: 'Flow view' }));
      leftG.appendChild(makeSeg('fm', [['previews', 'User Journey'], ['matrix', 'State Matrix'], ['cards', 'Compact Map']]));
      var fls = flows();
      if (fls.length > 2) rightG.appendChild(makeSelect('Filter flow', 'f', fls.map(function (f) { return [f, f === 'all' ? 'All flows' : f]; })));
      rightG.appendChild(Object.assign(document.createElement('span'), { className: 'pd-intro-note', textContent: 'Click any state pill or action branch to preview live' }));
    } else if (state.v === 'components') {
      leftG.appendChild(Object.assign(document.createElement('span'), { className: 'pd-subbar-label', textContent: 'Components' }));
      leftG.appendChild(makeSeg('', [['product', 'Product', compFilter === 'product'], ['library', 'Library', compFilter === 'library'], ['native', 'Native', compFilter === 'native'], ['all', 'All', compFilter === 'all']], function (v) { compFilter = v; renderComponents(); controls(); }));
      var inp = document.createElement('input'); inp.type = 'search'; inp.className = 'pd-search-input';
      inp.placeholder = 'Filter components…'; inp.value = compQuery; inp.setAttribute('aria-label', 'Filter components');
      inp.addEventListener('input', function () { compQuery = inp.value; renderComponents(); });
      rightG.appendChild(inp);
    } else if (state.v === 'palette') {
      leftG.appendChild(Object.assign(document.createElement('span'), { className: 'pd-subbar-label', textContent: 'Design tokens' }));
      leftG.appendChild(Object.assign(document.createElement('span'), { className: 'pd-intro-note', textContent: 'Click any swatch to copy hex · Official native color exports' }));
      if (platforms.indexOf('ios') >= 0 || platforms.indexOf('ipados') >= 0 || platforms.indexOf('macos') >= 0) {
        var bSwift = document.createElement('button'); bSwift.type = 'button'; bSwift.className = 'pd-btn-studio'; bSwift.textContent = 'Download Color.swift';
        bSwift.addEventListener('click', function () { downloadFile('Color+Tokens.swift', buildSwiftColors(), 'text/plain'); });
        rightG.appendChild(bSwift);
      }
      if (platforms.indexOf('android') >= 0) {
        var bKt = document.createElement('button'); bKt.type = 'button'; bKt.className = 'pd-btn-studio primary'; bKt.textContent = 'Download Color.kt';
        bKt.addEventListener('click', function () { downloadFile('Color.kt', buildKotlinColors(), 'text/plain'); });
        rightG.appendChild(bKt);
      }
    }
    subBar.appendChild(leftG); subBar.appendChild(rightG);

    /* 4. Slide-over Inspector Drawer content: Quick Presets + Common + Platform-Specific (iOS / Android) */
    drawerBody.innerHTML = '';
    var inspPlat = state.p === 'compare' ? (window._pdInspPlat || platforms[0]) : state.p;
    if (platforms.indexOf(inspPlat) < 0) inspPlat = platforms[0];
    var quick = document.createElement('div'); quick.className = 'pd-inspector-quick';
    var bStress = document.createElement('button'); bStress.type = 'button'; bStress.className = 'pd-btn-studio';
    bStress.textContent = 'Stress test (+40% + AX2)';
    bStress.addEventListener('click', function () {
      state.l = 'long'; state.bt = 'on';
      state.t = inspPlat === 'android' ? '1.5' : (inspPlat === 'macos' ? '' : 'AX2');
      render(); toast('Stress test active: long text + large type + bold');
    });
    var bReset = document.createElement('button'); bReset.type = 'button'; bReset.className = 'pd-btn-studio';
    bReset.textContent = 'Reset';
    bReset.addEventListener('click', function () {
      state.l = languages[0]; state.t = defaultSize(ap); state.z = '1'; state.c = 'standard'; state.m = 'on'; state.tr = 'on';
      state.bt = 'off'; state.bs = 'off'; state.dwc = 'off'; state.ool = 'off'; state.ds = '1'; state.dy = 'brand';
      state.cv = 'normal'; state.kb = 'off'; state.sa = 'off'; state.an = 'off';
      render(); toast('Inspector reset to defaults');
    });
    quick.appendChild(bStress); quick.appendChild(bReset);
    drawerBody.appendChild(quick);

    /* Common Section (all platforms) */
    var secCommon = document.createElement('section'); secCommon.className = 'pd-inspector-sec';
    secCommon.innerHTML = '<h3>Common · All Platforms</h3>';
    secCommon.appendChild(drawerField('Language & direction', makeSelect('Language', 'l', languages.map(function (l) { return [l, l.toUpperCase()]; }).concat([['long', 'Long (+40% pseudo-text)'], ['rtl', 'RTL (mirror)']]) )));
    if (ap !== 'macos') secCommon.appendChild(drawerField('Orientation', makeSeg('o', [['portrait', 'Portrait'], ['landscape', 'Landscape']])));
    secCommon.appendChild(drawerField('Color vision (WCAG 1.4.1)', makeSelect('Color vision', 'cv', [['normal', 'Normal vision'], ['deuteranopia', 'Deuteranopia (red-green)'], ['protanopia', 'Protanopia (red-weak)'], ['tritanopia', 'Tritanopia (blue-yellow)'], ['grayscale', 'Grayscale (achromatopsia)']])));
    secCommon.appendChild(drawerField('Zoom', makeSeg('z', [['1', '100 %'], ['0.75', '75 %'], ['0.67', '67 %'], ['0.5', '50 %']])));
    secCommon.appendChild(drawerField('Virtual keyboard', makeSeg('kb', [['off', 'Off'], ['on', 'On']])));
    secCommon.appendChild(drawerField('Safe areas overlay', makeSeg('sa', [['off', 'Off'], ['on', 'On']])));
    secCommon.appendChild(drawerField('Annotations', makeSelect('Annotations', 'an', [['off', 'Off'], ['native', 'Components'], ['hit', 'Touch targets (44pt / 48dp)'], ['a11y', 'Screen reader order (VoiceOver / TalkBack)']])));
    secCommon.appendChild(drawerField('Gallery build notes', makeSeg('n', [['on', 'Visible'], ['off', 'Hidden']])));
    drawerBody.appendChild(secCommon);

    drawerBody.appendChild(Object.assign(document.createElement('div'), { className: 'pd-inspector-divider' }));

    /* Platform-Specific Inspector (Apple iOS vs Android) */
    var secPlat = document.createElement('section'); secPlat.className = 'pd-inspector-sec';
    var platHead = document.createElement('div'); platHead.className = 'pd-inspector-plat-head';
    platHead.innerHTML = '<h3>' + (inspPlat === 'android' ? 'Android Inspector' : (inspPlat === 'macos' ? 'macOS Inspector' : 'iOS Inspector')) + '</h3>' +
      '<span class="pd-inspector-plat-badge">' + (inspPlat === 'android' ? 'M3 / Compose' : 'Xcode Overrides') + '</span>';
    secPlat.appendChild(platHead);
    if (platforms.length > 1) {
      secPlat.appendChild(makeSeg('', platforms.map(function (p) { return [p, PLATFORM_NAME[p] || p, inspPlat === p]; }), function (v) {
        window._pdInspPlat = v;
        if (state.p !== 'compare') state.p = v;
        render();
      }));
    }
    var pDevs = devicesFor(inspPlat);
    if (pDevs.length > 1) secPlat.appendChild(drawerField(inspPlat === 'android' ? 'Window / Foldable posture' : 'Device frame', makeSelect('Device frame', 'd', pDevs.map(function (d) { return [d[0], d[1]]; }))));
    var sizes = sizesFor(inspPlat);
    if (inspPlat === 'android') {
      if (sizes.length > 1) secPlat.appendChild(drawerField('Font scale', makeSelect('Font scale', 't', sizes.map(function (s) { return [s, Math.round(+s * 100) + ' %']; }))));
      secPlat.appendChild(drawerField('Display size', makeSeg('ds', [['0.9', 'Small'], ['1', 'Default'], ['1.1', 'Large'], ['1.2', 'Largest']])));
      secPlat.appendChild(drawerField('Bold text', makeSeg('bt', [['off', 'Off'], ['on', 'On']])));
      secPlat.appendChild(drawerField('High contrast text', makeSeg('c', [['standard', 'Standard'], ['increased', 'High']])));
      secPlat.appendChild(drawerField('Remove animations', makeSeg('m', [['on', 'Off'], ['reduced', 'On']])));
      secPlat.appendChild(drawerField('Dynamic Color (Material You)', makeSelect('Dynamic Color', 'dy', [['brand', 'Brand palette'], ['teal', 'Wallpaper · Teal'], ['blue', 'Wallpaper · Blue'], ['amber', 'Wallpaper · Warm']])));
    } else {
      if (sizes.length > 1) secPlat.appendChild(drawerField('Dynamic Type', makeSelect('Dynamic Type', 't', sizes.map(function (s) { return [s, s]; }))));
      secPlat.appendChild(drawerField('Bold Text', makeSeg('bt', [['off', 'Off'], ['on', 'On']])));
      secPlat.appendChild(drawerField('Button Shapes', makeSeg('bs', [['off', 'Off'], ['on', 'On']])));
      secPlat.appendChild(drawerField('Increase Contrast', makeSeg('c', [['standard', 'Standard'], ['increased', 'Increased']])));
      secPlat.appendChild(drawerField('Reduce Transparency', makeSeg('tr', [['on', 'Off'], ['reduced', 'On']])));
      secPlat.appendChild(drawerField('Reduce Motion', makeSeg('m', [['on', 'Off'], ['reduced', 'On']])));
      secPlat.appendChild(drawerField('Differentiate Without Color', makeSeg('dwc', [['off', 'Off'], ['on', 'On']])));
      secPlat.appendChild(drawerField('On/Off Labels (Toggle I/O)', makeSeg('ool', [['off', 'Off'], ['on', 'On']])));
      if (inspPlat === 'macos' && cfg.menuBar) secPlat.appendChild(drawerField('Mac Menu Bar', makeSelect('Mac Menu Bar', 'mn', [['', 'Closed']].concat(cfg.menuBar.map(function (m, i) { return [String(i), text(m.title, state.l)]; })))));
    }
    drawerBody.appendChild(secPlat);
  }
  function extractPaletteData(platform) {
    /* Reads the swatches kit.py palette generated, by their data attributes (never by the heading's words):
       data-appearance light|dark, data-contrast="increased" for the high-contrast set, data-platform for one
       platform's own colours, which override the shared ones for that platform only. */
    var out = { product: cfg.product || 'Product', light: {}, dark: {}, 'light-hc': {}, 'dark-hc': {}, skipped: [] };
    var sys = document.querySelector('section.pd-sys'); if (!sys) return out;
    var blocks = $$('.pd-swatches[data-appearance]', sys);
    function take(own) {
      blocks.forEach(function (el) {
        var plat = el.getAttribute('data-platform');
        if (own ? plat !== platform : !!plat) return;
        var mode = el.getAttribute('data-appearance') + (el.getAttribute('data-contrast') === 'increased' ? '-hc' : '');
        if (!out[mode]) return;
        $$('.pd-sw', el).forEach(function (sw) {
          var nameEl = sw.querySelector('b'), name = nameEl ? nameEl.textContent.trim() : '';
          var m = sw.textContent.replace(name, '').trim().match(/#[0-9a-fA-F]{3,8}|rgba?\([^)]+\)|oklch\([^)]+\)/);
          if (name && m) out[mode][name] = m[0];
        });
      });
    }
    take(false);
    if (platform) take(true);
    return out;
  }
  function camelName(s) { return String(s).replace(/[^a-zA-Z0-9]+([a-zA-Z0-9])/g, function (_, c) { return c.toUpperCase(); }).replace(/[^a-zA-Z0-9]/g, ''); }
  function pascalName(s) { var c = camelName(s); return c ? c[0].toUpperCase() + c.slice(1) : 'Token'; }
  function buildSwiftColors() {
    /* One file that compiles on iOS, iPadOS and macOS: UIColor where UIKit exists, NSColor otherwise, with the
       dark and increased-contrast appearances. The asset catalogue from tokens.py swift is the hand-off; this is a
       quick copy for a prototype. */
    var plat = platforms.indexOf('ios') >= 0 ? 'ios' : (platforms.indexOf('ipados') >= 0 ? 'ipados' : 'macos');
    var p = extractPaletteData(plat), keys = Object.keys(p.light), skipped = [];
    function hex(v) { var m = /^#([0-9a-f]{6})$/i.exec(String(v || '').trim()); return m ? '0x' + m[1].toUpperCase() : null; }
    var lines = [
      '// ' + p.product + ' · SwiftUI colour tokens (light, dark, increased contrast), copied from design.html.',
      '// The hand-off is the asset catalogue: tokens.py swift PALETTE.md -o handoff/apple',
      'import SwiftUI',
      '#if canImport(UIKit)',
      'import UIKit',
      'private func token(_ light: UInt32, _ dark: UInt32, _ lightHC: UInt32, _ darkHC: UInt32) -> Color {',
      '    Color(UIColor { traits in',
      '        let hc = traits.accessibilityContrast == .high',
      '        let rgb = traits.userInterfaceStyle == .dark ? (hc ? darkHC : dark) : (hc ? lightHC : light)',
      '        return UIColor(red: CGFloat((rgb >> 16) & 0xFF) / 255, green: CGFloat((rgb >> 8) & 0xFF) / 255, blue: CGFloat(rgb & 0xFF) / 255, alpha: 1)',
      '    })',
      '}',
      '#elseif canImport(AppKit)',
      'import AppKit',
      'private func token(_ light: UInt32, _ dark: UInt32, _ lightHC: UInt32, _ darkHC: UInt32) -> Color {',
      '    Color(NSColor(name: nil) { appearance in',
      '        let rgb: UInt32',
      '        switch appearance.bestMatch(from: [.aqua, .darkAqua, .accessibilityHighContrastAqua, .accessibilityHighContrastDarkAqua]) {',
      '        case .darkAqua?: rgb = dark',
      '        case .accessibilityHighContrastAqua?: rgb = lightHC',
      '        case .accessibilityHighContrastDarkAqua?: rgb = darkHC',
      '        default: rgb = light',
      '        }',
      '        return NSColor(srgbRed: CGFloat((rgb >> 16) & 0xFF) / 255, green: CGFloat((rgb >> 8) & 0xFF) / 255, blue: CGFloat(rgb & 0xFF) / 255, alpha: 1)',
      '    })',
      '}',
      '#endif',
      '',
      '/// Use as PaletteColors.primary (a namespace, so no name clashes with Color.primary or Color.secondary).',
      'enum PaletteColors {'
    ];
    keys.forEach(function (k) {
      var l = hex(p.light[k]), d = hex(p.dark[k] || p.light[k]);
      var lhc = hex(p['light-hc'][k]) || l, dhc = hex(p['dark-hc'][k]) || d;
      if (!l || !d) { skipped.push(k + ' (' + p.light[k] + ')'); return; }
      lines.push('    static let ' + camelName(k) + ' = token(' + [l, d, lhc, dhc].join(', ') + ')');
    });
    lines.push('}');
    if (skipped.length) lines.push('', '// Not opaque #RRGGBB, left to the asset catalogue: ' + skipped.join(', '));
    lines.push('');
    return lines.join('\n');
  }
  function buildKotlinColors() {
    var p = extractPaletteData('android'), lines = [
      '// ' + p.product + ' · Official Jetpack Compose Material 3 Color Tokens',
      '// For full Theme.kt / Shape.kt / Type.kt, run: tokens.py compose PALETTE.md -o handoff/android',
      'package com.app.ui.theme',
      '',
      'import androidx.compose.ui.graphics.Color',
      '',
      '// Light palette'
    ];
    Object.keys(p.light).forEach(function (k) {
      var hex = String(p.light[k]).replace(/^#/, '').toUpperCase();
      if (/^[0-9A-F]{6}$/.test(hex)) lines.push('val Light' + pascalName(k) + ' = Color(0xFF' + hex + ')');
    });
    lines.push('', '// Dark palette');
    Object.keys(p.dark).forEach(function (k) {
      var hex = String(p.dark[k]).replace(/^#/, '').toUpperCase();
      if (/^[0-9A-F]{6}$/.test(hex)) lines.push('val Dark' + pascalName(k) + ' = Color(0xFF' + hex + ')');
    });
    lines.push('');
    return lines.join('\n');
  }
  function copyText(str, okMsg) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(str).then(function () { toast(okMsg); }, function () { toast('Copy blocked by browser'); });
    } else {
      var ta = document.createElement('textarea'); ta.value = str; document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); toast(okMsg); } catch (e) { toast('Copy unavailable'); }
      ta.remove();
    }
  }
  function downloadFile(name, content, mime) {
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([content], { type: mime }));
    a.download = name; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
    toast('Downloaded ' + name);
  }
  function wirePaletteSwatches() {
    var sys = document.querySelector('section.pd-sys'); if (!sys || sys._wired) return;
    sys._wired = true;
    $$('.pd-sw', sys).forEach(function (sw) {
      sw.setAttribute('tabindex', '0'); sw.setAttribute('role', 'button'); sw.setAttribute('title', 'Click to copy hex value');
      var pick = function () {
        var nameEl = sw.querySelector('b'), name = nameEl ? nameEl.textContent.trim() : '';
        var m = sw.textContent.replace(name, '').match(/#[0-9a-fA-F]{3,8}|rgba?\([^)]+\)/);
        if (m) copyText(m[0], 'Copied ' + name + ' (' + m[0] + ')');
      };
      sw.addEventListener('click', pick);
      sw.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); pick(); } });
    });
  }
  var compStates = {}, compModes = {};
  function renderComponents() {
    compWrap.innerHTML = '';
    var ap = activePlatform();
    var items = {}, appScreens = screens.filter(function (s) { return !isSystem(s); });
    var addItem = function (key, kind, name, mapping, screenId, level, parts) {
      if (!items[key]) items[key] = { kind: kind, name: name, ios: '', macos: '', android: '', screens: {}, level: level || '', parts: [] };
      if (mapping.ios) items[key].ios = mapping.ios;
      if (mapping.macos) items[key].macos = mapping.macos;
      if (mapping.android) items[key].android = mapping.android;
      if (level && !items[key].level) items[key].level = level;
      if (parts && parts.length) parts.forEach(function (pt) { if (items[key].parts.indexOf(pt) < 0) items[key].parts.push(pt); });
      if (screenId) items[key].screens[screenId] = 1;
    };
    /* 1. Product reusable components (<template data-component>) with atomic level + nested parts */
    $$('template[data-component]').forEach(function (tpl) {
      var name = tpl.getAttribute('data-component');
      var plats = (tpl.getAttribute('data-platform') || '').split(/\s+/);
      var first = tpl.content.firstElementChild;
      var nat = tpl.getAttribute('data-native') || tpl.getAttribute('data-library') || tpl.getAttribute('data-custom') ||
        (first && (first.getAttribute('data-native') || first.getAttribute('data-library') || first.getAttribute('data-custom'))) || '';
      var map = {};
      if (plats.indexOf('ios') >= 0 || plats.indexOf('ipados') >= 0) map.ios = nat;
      if (plats.indexOf('macos') >= 0) map.macos = nat;
      if (plats.indexOf('android') >= 0) map.android = nat;
      var parts = (tpl.getAttribute('data-parts') || '').split(/\s+/).filter(Boolean);
      $$('[data-use]', tpl.content).forEach(function (u) {
        var un = u.getAttribute('data-use');
        if (un && parts.indexOf(un) < 0) parts.push(un);
      });
      var level = tpl.getAttribute('data-level') || (parts.length ? 'organism' : 'molecule');
      addItem('product:' + name, 'product', name, map, null, level, parts);
    });
    /* 2. Scan screen templates for usages, native components, and library components */
    appScreens.forEach(function (sc) {
      platforms.forEach(function (plat) {
        var tpl = templates.filter(function (t) { return t.getAttribute('data-screen') === sc.id && (t.getAttribute('data-platform') || '').split(/\s+/).indexOf(plat) >= 0; })[0];
        if (!tpl) return;
        var frag = tpl.content.cloneNode(true);
        $$('[data-use]', frag).forEach(function (el) {
          var u = el.getAttribute('data-use');
          addItem('product:' + u, 'product', u, {}, sc.id);
        });
        $$('[data-library]', frag).forEach(function (el) {
          var lib = el.getAttribute('data-library'), map = {}; map[plat] = lib;
          addItem('library:' + lib, 'library', lib, map, sc.id);
        });
        $$('[data-native]', frag).forEach(function (el) {
          if (el.hasAttribute('data-component')) return;
          var nat = el.getAttribute('data-native'), map = {}; map[plat] = nat;
          addItem('native:' + plat + ':' + nat, 'native', nat, map, sc.id);
        });
      });
    });
    /* Propagate parent screen usage down to atomic parts */
    Object.keys(items).forEach(function (k) {
      var it = items[k];
      it.parts.forEach(function (pt) {
        var sub = items['product:' + pt];
        if (sub) Object.keys(it.screens).forEach(function (sid) { sub.screens[sid] = 1; });
      });
    });
    var q = compQuery.trim().toLowerCase();
    var list = Object.keys(items).map(function (k) { return items[k]; }).filter(function (it) {
      if (compFilter !== 'all' && it.kind !== compFilter) return false;
      if (q && (it.name + ' ' + it.ios + ' ' + it.android + ' ' + it.level + ' ' + it.parts.join(' ')).toLowerCase().indexOf(q) < 0) return false;
      return true;
    }).sort(function (a, b) {
      var ord = { product: 0, library: 1, native: 2, custom: 3 };
      var lvl = { organism: 0, molecule: 1, atom: 2, '': 3 };
      return (ord[a.kind] - ord[b.kind]) || (lvl[a.level || ''] - lvl[b.level || '']) || a.name.localeCompare(b.name);
    });
    var grid = document.createElement('div'); grid.className = 'pd-comp-grid';
    var baseMode = resolveAppearance(state.a === 'both' ? 'auto' : state.a);
    list.forEach(function (it) {
      var card = document.createElement('article'); card.className = 'pd-comp-card';
      var badges = '<span class="pd-comp-badges">' +
        (it.level ? '<span class="pd-comp-level">' + esc(it.level) + '</span>' : '') +
        '<span class="pd-comp-kind ' + it.kind + '">' + esc(it.kind) + '</span></span>';
      card.innerHTML = '<div class="pd-comp-top"><span class="pd-comp-name">' + esc(it.name) + '</span>' + badges + '</div>';
      if (it.kind === 'product') {
        var tpl = $$('template[data-component="' + it.name + '"]').filter(function (t) { return (t.getAttribute('data-platform') || '').split(/\s+/).indexOf(ap) >= 0; })[0];
        if (tpl) {
          var variants = (tpl.getAttribute('data-variants') || '').split(/[\s,]+/).filter(Boolean);
          if (!variants.length) {
            $$('[data-state]', tpl.content).forEach(function (el) {
              el.getAttribute('data-state').split(/\s+/).forEach(function (s) { if (s && variants.indexOf(s) < 0) variants.push(s); });
            });
          }
          var activeVar = compStates[it.name] || variants[0] || '';
          var cMode = compModes[it.name] || baseMode;
          var prev = document.createElement('div');
          prev.className = 'pd-comp-preview ' + ({ ios: 'ios ios-grouped', ipados: 'ios ipados', macos: 'macos', android: 'md' }[ap]);
          prev.setAttribute('data-appearance', cMode);
          typeVars(prev, ap, defaultSize(ap)); systemColours(prev, cMode, state.c);
          var sampleRaw = tpl.getAttribute('data-sample') || '';
          if (sampleRaw) {
            var sArgs = {};
            sampleRaw.split(/\s+/).forEach(function (pair) { var i = pair.indexOf(':'); if (i > 0) sArgs[pair.slice(0, i)] = pair.slice(i + 1); });
            prev.innerHTML = tpl.innerHTML.replace(/\{([a-z][\w-]*)\}/gi, function (m, k) { return Object.prototype.hasOwnProperty.call(sArgs, k) ? esc(sArgs[k]) : m; });
          } else {
            prev.appendChild(tpl.content.cloneNode(true));
          }
          expand(prev, ap);
          if (activeVar) {
            $$('[data-state]', prev).forEach(function (el) { if (el.getAttribute('data-state').split(/\s+/).indexOf(activeVar) < 0) el.remove(); });
            $$('[data-not-state]', prev).forEach(function (el) { if (el.getAttribute('data-not-state').split(/\s+/).indexOf(activeVar) >= 0) el.remove(); });
          }
          localise(prev, state.l);
          if (window.pdIcons) window.pdIcons.apply(prev, ap);
          card.appendChild(prev);

          /* Interactive variant pills + Light/Dark switch per component card */
          var varBar = document.createElement('div'); varBar.className = 'pd-comp-vars';
          var leftV = document.createElement('div'); leftV.className = 'pd-comp-uses';
          if (variants.length > 1) {
            variants.forEach(function (vName) {
              var vb = document.createElement('button'); vb.type = 'button'; vb.className = 'pd-state-pill' + stateKindClass(vName);
              vb.textContent = vName; vb.setAttribute('aria-pressed', String(activeVar === vName));
              vb.addEventListener('click', function () { compStates[it.name] = vName; renderComponents(); });
              leftV.appendChild(vb);
            });
          }
          var modeBtn = document.createElement('button'); modeBtn.type = 'button'; modeBtn.className = 'pd-comp-use-btn';
          modeBtn.textContent = cMode === 'dark' ? 'Dark' : 'Light';
          modeBtn.title = 'Toggle preview appearance';
          modeBtn.addEventListener('click', function () { compModes[it.name] = cMode === 'dark' ? 'light' : 'dark'; renderComponents(); });
          varBar.appendChild(leftV); varBar.appendChild(modeBtn);
          card.appendChild(varBar);
        }
      }
      var meta = document.createElement('div'); meta.className = 'pd-comp-meta';
      if (it.parts.length) {
        var pRow = document.createElement('div'); pRow.className = 'pd-comp-parts';
        pRow.innerHTML = '<span>Composed of:</span>';
        it.parts.forEach(function (pt) {
          var pb = document.createElement('button'); pb.type = 'button'; pb.className = 'pd-comp-use-btn';
          pb.textContent = pt;
          pb.addEventListener('click', function () { compFilter = 'product'; compQuery = pt; controls(); renderComponents(); });
          pRow.appendChild(pb);
        });
        meta.appendChild(pRow);
      }
      var scIds = Object.keys(it.screens);
      if (scIds.length) {
        var uses = document.createElement('div'); uses.className = 'pd-comp-uses';
        uses.innerHTML = '<span>Used in:</span>';
        scIds.forEach(function (sid) {
          var sc = screens.filter(function (s) { return s.id === sid; })[0];
          var btn = document.createElement('button'); btn.type = 'button'; btn.className = 'pd-comp-use-btn';
          btn.textContent = sc ? (sc.title || sc.id) : sid;
          btn.addEventListener('click', function () { state.v = 'screens'; state.s = sid; state.f = 'all'; render(); });
          uses.appendChild(btn);
        });
        meta.appendChild(uses);
      }
      if (it.ios || it.macos || it.android) {
        var tech = document.createElement('details'); tech.className = 'pd-comp-tech';
        var bodyHtml = '<div class="pd-comp-tech-body">';
        if (it.ios) bodyHtml += '<div><b>iOS 27:</b> <code>' + esc(it.ios) + '</code></div>';
        if (it.macos) bodyHtml += '<div><b>macOS 27:</b> <code>' + esc(it.macos) + '</code></div>';
        if (it.android) bodyHtml += '<div><b>Android M3E:</b> <code>' + esc(it.android) + '</code></div>';
        bodyHtml += '</div>';
        tech.innerHTML = '<summary>Platform mapping</summary>' + bodyHtml;
        meta.appendChild(tech);
      }
      card.appendChild(meta);
      grid.appendChild(card);
    });
    if (!list.length) {
      compWrap.innerHTML = '<p class="pd-intro-note">No components match your filter.</p>';
    } else if (compFilter === 'product' && !q) {
      var groups = [['organism', 'Organisms · Composite modules'], ['molecule', 'Molecules · Reusable patterns'], ['atom', 'Atoms · Core primitives']];
      var cardMap = {};
      Array.prototype.slice.call(grid.children).forEach(function (c, i) { cardMap[list[i].name] = c; });
      groups.forEach(function (g) {
        var sub = list.filter(function (it) { return (it.level || 'molecule') === g[0]; });
        if (!sub.length) return;
        var sec = document.createElement('section'); sec.className = 'pd-comp-sec';
        sec.innerHTML = '<h2 class="pd-comp-sec-title">' + esc(g[1]) + ' <span>(' + sub.length + ')</span></h2>';
        var subGrid = document.createElement('div'); subGrid.className = 'pd-comp-grid';
        sub.forEach(function (it) { if (cardMap[it.name]) subGrid.appendChild(cardMap[it.name]); });
        sec.appendChild(subGrid);
        compWrap.appendChild(sec);
      });
    } else {
      compWrap.appendChild(grid);
    }

    /* App-wide official SF Symbols / Material Symbols catalog */
    if (window.pdIcons && !q) {
      var apSym = activePlatform();
      var iconByKey = {};
      (window.pdIcons.names ? window.pdIcons.names() : []).forEach(function (n) { iconByKey[n.name] = n; });
      var usedSyms = {};
      $$('template[data-screen]').forEach(function (tpl) {
        var sid = tpl.getAttribute('data-screen');
        if (sid === 'components') return;
        var splats = (tpl.getAttribute('data-platform') || '').split(/\s+/);
        if (splats.indexOf(apSym) < 0) return;
        var clone = tpl.content.cloneNode(true);
        /* Also expand data-use components (matching the active platform) so symbols inside components are counted */
        $$('[data-use]', clone).forEach(function (u) {
          var cname = u.getAttribute('data-use');
          var def = $$('template[data-component="' + cname + '"]').filter(function (d) {
            return (d.getAttribute('data-platform') || '').split(/\s+/).indexOf(apSym) >= 0;
          })[0];
          if (def) {
            var dclone = def.content.cloneNode(true);
            var params = {};
            (u.getAttribute('data-with') || '').trim().split(/\s+/).forEach(function (p) {
              var i = p.indexOf(':'); if (i > 0) params[p.slice(0, i)] = p.slice(i + 1);
            });
            $$('[data-icon]', dclone).forEach(function (ic) {
              var v = ic.getAttribute('data-icon');
              if (v && v.charAt(0) === '{' && v.charAt(v.length - 1) === '}') {
                var k = v.slice(1, -1); if (params[k]) ic.setAttribute('data-icon', params[k]);
              }
            });
            u.appendChild(dclone);
          }
        });
        $$('[data-icon]', clone).forEach(function (ic) {
          var key = ic.getAttribute('data-icon');
          if (!key || key.indexOf('{') !== -1 || !iconByKey[key]) return;
          if (!usedSyms[key]) usedSyms[key] = { meta: iconByKey[key], screens: {} };
          usedSyms[key].screens[sid] = true;
        });
      });
      var usedKeys = Object.keys(usedSyms).sort();
      if (usedKeys.length) {
        var symSec = document.createElement('section'); symSec.className = 'pd-comp-sec';
        var symHeading = apSym === 'android' ? 'Material Symbols used in this app' : 'SF Symbols used in this app';
        symSec.innerHTML = '<h2 class="pd-comp-sec-title">' + symHeading + ' <span>(' + usedKeys.length + ')</span></h2>';
        var symGrid = document.createElement('div'); symGrid.className = 'pd-sym-grid';
        usedKeys.forEach(function (key) {
          var entry = usedSyms[key];
          var symName = apSym === 'android' ? entry.meta.materialSymbol : entry.meta.sfSymbol;
          var card = document.createElement('button'); card.type = 'button'; card.className = 'pd-sym-card';
          card.innerHTML = '<span class="pd-sym-glyph">' + window.pdIcons.svg(key, apSym) + '</span>'
            + '<span class="pd-sym-info"><strong class="pd-sym-name">' + esc(symName) + '</strong>'
            + '<span class="pd-sym-screens">' + Object.keys(entry.screens).map(function (sid) {
                var sc = screens.filter(function (s) { return s.id === sid; })[0];
                return esc(sc ? (sc.title || sid) : sid);
              }).join(' · ') + '</span></span>';
          card.title = 'Click to copy ' + symName;
          card.addEventListener('click', function () { copyText(symName, 'Copied ' + symName); });
          symGrid.appendChild(card);
        });
        symSec.appendChild(symGrid);
        compWrap.appendChild(symSec);
      }
    }
  }
  function renderFlow() {
    flowWrap.innerHTML = '';
    var ap = activePlatform();
    var appScreens = screens.filter(function (s) { return !isSystem(s) && (state.f === 'all' || s.flow === state.f); });
    var dev = device(ap, state.d);
    var appMode = resolveAppearance(state.a === 'both' ? 'auto' : state.a);
    var scale = 198 / dev[2];
    var miniH = Math.min(Math.round(dev[3] * scale), 430);

    /* State Readiness Summary Bar (PO coverage at a glance) */
    if (appScreens.length) {
      var readyBar = document.createElement('div'); readyBar.className = 'pd-readiness';
      readyBar.innerHTML = '<span class="pd-readiness-title">State readiness</span>';
      appScreens.forEach(function (sc) {
        var sts = sc.states || ['default'];
        var hasErr = sts.some(function (x) { return /error|invalid|offline|fail/.test(x); });
        var ok = sts.length >= 2 && (sc.presentation === 'sheet' || sc.presentation === 'dialog' || hasErr || sts.indexOf('loading') >= 0);
        var chip = document.createElement('button'); chip.type = 'button'; chip.className = 'pd-readiness-chip';
        chip.innerHTML = '<span class="pd-readiness-dot' + (ok ? '' : ' warn') + '"></span><span>' + esc(sc.title || sc.id) + '</span><small>' + esc(sts.join(' · ')) + '</small>';
        chip.addEventListener('click', function () { state.v = 'screens'; state.s = sc.id; render(); });
        readyBar.appendChild(chip);
      });
      flowWrap.appendChild(readyBar);
    }

    if (state.fm === 'matrix') {
      appScreens.forEach(function (sc) {
        var row = document.createElement('section'); row.className = 'pd-matrix-row';
        row.innerHTML = '<div class="pd-matrix-head"><h3>' + esc(sc.title || sc.id) + '</h3><span class="pd-flow-badge">' + esc((sc.states || ['default']).length + ' states · ' + (sc.presentation || 'screen')) + '</span></div>';
        var grid = document.createElement('div'); grid.className = 'pd-matrix-grid';
        (sc.states || ['default']).forEach(function (st) {
          var cell = document.createElement('div'); cell.className = 'pd-matrix-cell';
          var mini = document.createElement('div'); mini.className = 'pd-flow-mini'; mini.style.height = miniH + 'px';
          var inner = document.createElement('div'); inner.className = 'pd-flow-mini-inner'; inner.style.transform = 'scale(' + scale.toFixed(4) + ')';
          inner.appendChild(frame(sc, { p: ap, d: state.d, a: appMode, st: st, t: defaultSize(ap), l: state.l, c: state.c, m: 'reduced', tr: state.tr, mn: '', n: 'off', cv: state.cv, bt: state.bt, dy: state.dy, mini: true }));
          mini.appendChild(inner);
          cell.appendChild(mini);
          cell.appendChild(Object.assign(document.createElement('span'), { className: stateKindClass(st).trim(), textContent: st }));
          cell.addEventListener('click', function () { state.v = 'screens'; state.s = sc.id; screenStates[sc.id] = st; render(); });
          grid.appendChild(cell);
        });
        row.appendChild(grid);
        flowWrap.appendChild(row);
      });
      return;
    }
    var groups = {}, order = [];
    appScreens.forEach(function (s) {
      var f = s.flow || 'Main flow';
      if (!groups[f]) { groups[f] = []; order.push(f); }
      groups[f].push(s);
    });
    var byId = {}; appScreens.forEach(function (s) { byId[s.id] = s; });
    order.forEach(function (flowName) {
      var list = groups[flowName];
      var sec = document.createElement('section'); sec.className = 'pd-flow-group';
      sec.innerHTML = '<div class="pd-flow-header"><h2>' + esc(flowName.replace(/[-_]+/g, ' ')) + '</h2><span>' + list.length + ' screen' + (list.length === 1 ? '' : 's') + ' · click states or branches to preview live</span></div>';
      var canvas = document.createElement('div'); canvas.className = 'pd-flow-canvas';
      var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.setAttribute('class', 'pd-flow-svg');
      svg.innerHTML = '<defs><marker id="pd-arrow-fwd" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--pd-accent)"/></marker><marker id="pd-arrow-back" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--pd-ink2)"/></marker></defs>';
      canvas.appendChild(svg);
      var nodeMap = {};
      var usePreviews = state.fm !== 'cards';
      list.forEach(function (sc) {
        var card = document.createElement('div'); card.className = 'pd-flow-node' + (usePreviews ? ' with-preview' : '');
        var activeSt = screenStates[sc.id] && (sc.states || []).indexOf(screenStates[sc.id]) >= 0 ? screenStates[sc.id] : ((sc.states && sc.states[0]) || 'default');
        if (usePreviews) {
          var mini = document.createElement('div'); mini.className = 'pd-flow-mini'; mini.style.height = miniH + 'px';
          var inner = document.createElement('div'); inner.className = 'pd-flow-mini-inner'; inner.style.transform = 'scale(' + scale.toFixed(4) + ')';
          inner.appendChild(frame(sc, { p: ap, d: state.d, a: appMode, st: activeSt, t: defaultSize(ap), l: state.l, c: state.c, m: 'reduced', tr: state.tr, mn: '', n: 'off', cv: state.cv, bt: state.bt, dy: state.dy, mini: true }));
          mini.appendChild(inner);
          mini.addEventListener('click', function () { state.v = 'screens'; state.s = sc.id; state.f = 'all'; screenStates[sc.id] = activeSt; render(); });
          card.appendChild(mini);
        }
        var meta = document.createElement('div');
        var top = document.createElement('div'); top.className = 'pd-flow-node-top';
        top.innerHTML = '<span class="pd-flow-node-title">' + esc(sc.title || sc.id) + '</span>' + (sc.presentation ? '<span class="pd-flow-badge">' + esc(sc.presentation) + '</span>' : '');
        top.addEventListener('click', function () { state.v = 'screens'; state.s = sc.id; state.f = 'all'; screenStates[sc.id] = activeSt; render(); });
        meta.appendChild(top);
        if (!usePreviews && sc.what) { var p = document.createElement('p'); p.className = 'pd-flow-what'; p.textContent = sc.what; meta.appendChild(p); }
        var stWrap = document.createElement('div'); stWrap.className = 'pd-flow-states';
        (sc.states || ['default']).forEach(function (st) {
          var sb = document.createElement('button'); sb.type = 'button'; sb.className = 'pd-flow-state' + stateKindClass(st);
          sb.textContent = st; sb.setAttribute('aria-pressed', String(activeSt === st));
          sb.addEventListener('click', function (ev) { ev.stopPropagation(); screenStates[sc.id] = st; renderFlow(); });
          stWrap.appendChild(sb);
        });
        meta.appendChild(stWrap);
        if (sc.touch && sc.touch.length) {
          var tw = document.createElement('div'); tw.className = 'pd-flow-touches';
          sc.touch.forEach(function (t) {
            var target = byId[t.to] ? (byId[t.to].title || t.to) : (t.to || 'action');
            var isEnd = !byId[t.to];
            var isErr = t.outcome === 'error' || t.outcome === 'validation' || /error|invalid|offline|denied/.test(String(t.toState || '').toLowerCase());
            var row = document.createElement('button'); row.type = 'button'; row.className = 'pd-flow-touch' + (isErr ? ' is-error' : '');
            row.innerHTML = '<span>' + esc(t['do'] || '') + '</span><small class="' + (isErr ? 'err' : (isEnd ? 'end' : '')) + '">→ ' + esc(t.toState ? target + ' · ' + t.toState : target) + '</small>';
            row.addEventListener('click', function (ev) {
              ev.stopPropagation();
              if (t.toState && byId[t.to]) { screenStates[t.to] = t.toState; renderFlow(); }
              else if (byId[t.to]) { state.v = 'screens'; state.s = t.to; state.f = 'all'; render(); }
            });
            tw.appendChild(row);
          });
          meta.appendChild(tw);
        }
        card.appendChild(meta);
        canvas.appendChild(card);
        nodeMap[sc.id] = card;
      });
      sec.appendChild(canvas);
      flowWrap.appendChild(sec);
      requestAnimationFrame(function () {
        var cRect = canvas.getBoundingClientRect();
        var idxMap = {};
        list.forEach(function (s, idx) { idxMap[s.id] = idx; });
        var seenPairs = {}, multiTopCount = 0, backCount = 0, inAdjCount = {};
        list.forEach(function (sc) {
          var fromEl = nodeMap[sc.id]; if (!fromEl) return;
          var fr = fromEl.getBoundingClientRect(), fromIdx = idxMap[sc.id];
          (sc.touch || []).forEach(function (t) {
            var toEl = nodeMap[t.to]; if (!toEl || toEl === fromEl) return;
            var pairKey = sc.id + '->' + t.to;
            if (seenPairs[pairKey]) return;
            seenPairs[pairKey] = 1;
            var tr = toEl.getBoundingClientRect(), toIdx = idxMap[t.to];
            var forward = toIdx > fromIdx, hops = Math.abs(toIdx - fromIdx);
            var d = '';
            if (forward && hops === 1) {
              var slot = inAdjCount[t.to] || 0; inAdjCount[t.to] = slot + 1;
              var anchorY = usePreviews ? 180 : 72;
              var x1 = fr.right - cRect.left;
              var y1 = (fr.top - cRect.top) + anchorY + slot * 16;
              var x2 = tr.left - cRect.left - 3;
              var y2 = (tr.top - cRect.top) + anchorY + slot * 16;
              var dx = Math.max((x2 - x1) * .45, 22);
              d = 'M ' + x1 + ' ' + y1 + ' C ' + (x1 + dx) + ' ' + y1 + ', ' + (x2 - dx) + ' ' + y2 + ', ' + x2 + ' ' + y2;
            } else if (forward && hops > 1) {
              var lift = 22 + (multiTopCount++) * 12;
              var x1t = (fr.left + fr.width * .72) - cRect.left;
              var y1t = fr.top - cRect.top;
              var x2t = (tr.left + tr.width * .28) - cRect.left;
              var y2t = tr.top - cRect.top - 3;
              var cy = Math.min(y1t, y2t) - lift;
              d = 'M ' + x1t + ' ' + y1t + ' C ' + x1t + ' ' + cy + ', ' + x2t + ' ' + cy + ', ' + x2t + ' ' + y2t;
            } else {
              var drop = 20 + (backCount++) * 12;
              var x1b = (fr.left + fr.width * .28) - cRect.left;
              var y1b = fr.bottom - cRect.top;
              var x2b = (tr.left + tr.width * .72) - cRect.left;
              var y2b = tr.bottom - cRect.top + 3;
              var cyb = Math.max(y1b, y2b) + drop;
              d = 'M ' + x1b + ' ' + y1b + ' C ' + x1b + ' ' + cyb + ', ' + x2b + ' ' + cyb + ', ' + x2b + ' ' + y2b;
            }
            var path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
            path.setAttribute('class', 'pd-flow-edge' + (forward ? '' : ' dismiss'));
            path.setAttribute('d', d);
            path.setAttribute('marker-end', forward ? 'url(#pd-arrow-fwd)' : 'url(#pd-arrow-back)');
            svg.appendChild(path);
          });
        });
      });
    });
  }
  function conditions() {
    var apps = state.a === 'both' ? ['light', 'dark'] : [resolveAppearance(state.a)];
    var plats = state.p === 'compare' ? platforms.slice(0, 2) : [state.p];
    var out = [];
    plats.forEach(function (plat) {
      var devId = plat === activePlatform() ? state.d : device(plat, '')[0];
      var tSize = sizesFor(plat).indexOf(state.t) >= 0 ? state.t : defaultSize(plat);
      apps.forEach(function (a) {
        out.push({ p: plat, d: devId, o: state.o, a: a, st: state.st, t: tSize, l: state.l, c: state.c, m: state.m, tr: state.tr, mn: state.mn, n: state.n, bt: state.bt, bs: state.bs, dwc: state.dwc, ool: state.ool, ds: state.ds, dy: state.dy, cv: state.cv, kb: state.kb, sa: state.sa });
      });
    });
    return out;
  }
  function renderFocus() {
    focusWrap.innerHTML = '';
    var appScreens = screens.filter(function (s) { return !isSystem(s); });
    if (!appScreens.length) return;
    var active = appScreens.filter(function (s) { return s.id === state.s; })[0] || appScreens[0];
    state.s = active.id;
    var byId = {}; appScreens.forEach(function (s) { byId[s.id] = s; });

    /* 1. Left Rail: screens grouped by flow with SC-01 codes */
    var rail = document.createElement('nav'); rail.className = 'pd-rail'; rail.setAttribute('aria-label', 'Screens');
    var groups = {}, order = [];
    appScreens.forEach(function (s) {
      var f = s.flow || 'Main flow';
      if (!groups[f]) { groups[f] = []; order.push(f); }
      groups[f].push(s);
    });
    order.forEach(function (fName) {
      var grp = document.createElement('div'); grp.className = 'pd-rail-group';
      grp.innerHTML = '<div class="pd-rail-label">' + esc(fName.replace(/[-_]+/g, ' ')) + '</div>';
      groups[fName].forEach(function (sc) {
        var btn = document.createElement('button'); btn.type = 'button'; btn.className = 'pd-rail-item';
        if (sc.id === active.id) btn.setAttribute('aria-current', 'page');
        var stCount = (sc.states || ['default']).length;
        btn.innerHTML = '<span class="pd-rail-text"><span class="pd-rail-title">' + esc(sc.title || sc.id) + '</span>' +
          '<span class="pd-rail-meta">' + esc((sc.presentation || 'screen') + ' · ' + stCount + ' state' + (stCount === 1 ? '' : 's')) + '</span></span>';
        btn.addEventListener('click', function () { state.s = sc.id; render(); });
        grp.appendChild(btn);
      });
      rail.appendChild(grp);
    });
    focusWrap.appendChild(rail);

    /* 2. Center Column: interactive live device frame(s) */
    var center = document.createElement('div'); center.className = 'pd-focus-center';
    center.style.zoom = state.z; center.setAttribute('data-annotations', state.an);
    var list = active.states || ['default'];
    var activeSt = screenStates[active.id] && list.indexOf(screenStates[active.id]) >= 0 ? screenStates[active.id] : (list.indexOf(state.st) >= 0 ? state.st : list[0]);
    var renderedFigs = [];
    conditions().forEach(function (c) {
      c.st = activeSt;
      var fig = frame(active, c);
      center.appendChild(fig);
      renderedFigs.push(fig);
    });
    focusWrap.setAttribute('data-multi', (renderedFigs.length > 1 || state.o === 'landscape') ? 'true' : 'false');
    focusWrap.appendChild(center);

    /* 3. Right Column: Screen Spec & Contract Panel */
    var panel = document.createElement('aside'); panel.className = 'pd-spec-panel'; panel.setAttribute('aria-label', 'Screen specification');
    var head = document.createElement('div'); head.className = 'pd-spec-head';
    head.innerHTML = '<div class="pd-spec-top"><h2>' + esc(active.title || active.id) + '</h2>' +
      (active.presentation ? '<span class="pd-flow-badge">' + esc(active.presentation) + '</span>' : '') + '</div>' +
      (active.what ? '<p>' + esc(active.what) + '</p>' : '');
    panel.appendChild(head);

    /* States selector */
    if (list.length > 1) {
      var stSec = document.createElement('div'); stSec.className = 'pd-spec-sec';
      stSec.innerHTML = '<h3>States (' + list.length + ')</h3>';
      var stRow = document.createElement('div'); stRow.className = 'pd-spec-states';
      list.forEach(function (stName) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'pd-state-pill' + stateKindClass(stName);
        b.textContent = stName; b.setAttribute('aria-pressed', String(activeSt === stName));
        b.addEventListener('click', function () { screenStates[active.id] = stName; render(); });
        stRow.appendChild(b);
      });
      stSec.appendChild(stRow);
      panel.appendChild(stSec);
    }

    /* Actions & transitions */
    if (active.touch && active.touch.length) {
      var acSec = document.createElement('div'); acSec.className = 'pd-spec-sec';
      acSec.innerHTML = '<h3>What each action does</h3>';
      var acList = document.createElement('div'); acList.className = 'pd-spec-actions';
      active.touch.forEach(function (t) {
        var target = byId[t.to] ? (byId[t.to].title || t.to) : (t.to || 'action');
        var isEnd = !byId[t.to];
        var isErr = t.outcome === 'error' || t.outcome === 'validation' || /error|invalid|offline|denied/.test(String(t.toState || '').toLowerCase());
        var row = document.createElement('button'); row.type = 'button'; row.className = 'pd-spec-action';
        row.innerHTML = '<span>' + esc(t['do'] || '') + '</span><small class="' + (isErr ? 'err' : (isEnd ? 'end' : '')) + '">→ ' + esc(t.toState ? target + ' · ' + t.toState : target) + '</small>';
        row.addEventListener('click', function () {
          if (t.toState && byId[t.to]) { state.s = t.to; screenStates[t.to] = t.toState; render(); }
          else if (byId[t.to]) { state.s = t.to; render(); }
          else toast('Dismisses / returns to previous screen');
        });
        acList.appendChild(row);
      });
      acSec.appendChild(acList);
      panel.appendChild(acSec);
    }

    /* Acceptance rules (PO / QA / Dev checklist — show max 3 upfront, expand rest) */
    if (active.rules && active.rules.length) {
      var rSec = document.createElement('div'); rSec.className = 'pd-spec-sec';
      var topRules = active.rules.slice(0, 3), extraRules = active.rules.slice(3);
      var rHtml = '<h3>Acceptance rules (' + active.rules.length + ')</h3><ul class="pd-spec-rules">' +
        topRules.map(function (rule) { return '<li>' + esc(rule) + '</li>'; }).join('') + '</ul>';
      if (extraRules.length) {
        rHtml += '<details class="pd-rules-more"><summary>Show ' + extraRules.length + ' more rule' + (extraRules.length === 1 ? '' : 's') + '</summary>' +
          '<ul class="pd-spec-rules">' + extraRules.map(function (rule) { return '<li>' + esc(rule) + '</li>'; }).join('') + '</ul></details>';
      }
      rSec.innerHTML = rHtml;
      panel.appendChild(rSec);
    }

    /* Components on this screen (no redundant Platform Structure block) */
    var specPlats = state.p === 'compare' ? platforms.slice(0, 2) : [state.p];
    var firstFig = renderedFigs[0];
    if (firstFig) {
      var natives = {}, libs = {}, own = {};
      renderedFigs.forEach(function (fg) {
        $$('.pd-content [data-native]', fg).forEach(function (el) { natives[el.getAttribute('data-native')] = 1; });
        $$('.pd-content [data-library]', fg).forEach(function (el) { libs[el.getAttribute('data-library')] = 1; });
        $$('.pd-content [data-component]', fg).forEach(function (el) { own[el.getAttribute('data-component')] = 1; });
      });
      var allChips = [];
      Object.keys(own).sort().forEach(function (k) { allChips.push(['product', k]); });
      Object.keys(libs).sort().forEach(function (k) { allChips.push(['library', k]); });
      Object.keys(natives).sort().forEach(function (k) { allChips.push(['native', k]); });
      if (allChips.length) {
        var cSec = document.createElement('div'); cSec.className = 'pd-spec-sec';
        cSec.innerHTML = '<h3>Components on this screen</h3>';
        var chips = document.createElement('div'); chips.className = 'pd-spec-chips';
        allChips.forEach(function (item) {
          var ch = document.createElement('button'); ch.type = 'button'; ch.className = 'pd-spec-chip ' + item[0];
          ch.textContent = item[1]; ch.title = 'Inspect in Components catalog';
          ch.addEventListener('click', function () { compFilter = item[0] === 'product' ? 'product' : 'all'; compQuery = item[1]; state.v = 'components'; render(); });
          chips.appendChild(ch);
        });
        cSec.appendChild(chips);
        panel.appendChild(cSec);
      }

      /* Official SF Symbols (iOS) / Material Symbols (Android) used on this screen */
      var symMap = {};
      renderedFigs.forEach(function (fg) {
        var plat = fg.getAttribute('data-platform');
        var attr = plat === 'android' ? 'data-symbol-android' : 'data-symbol-ios';
        $$('.pd-content [' + attr + ']', fg).forEach(function (el) {
          var sym = el.getAttribute(attr);
          var key = el.getAttribute('data-icon');
          if (sym) symMap[sym] = { kind: plat === 'android' ? 'Material Symbol' : 'SF Symbol', icon: key, plat: plat };
        });
      });
      var symKeys = Object.keys(symMap).sort();
      if (symKeys.length) {
        var sSec = document.createElement('div'); sSec.className = 'pd-spec-sec';
        var symTitle = state.p === 'compare' ? 'SF Symbols & Material Symbols' : (activePlatform() === 'android' ? 'Material Symbols' : 'SF Symbols');
        sSec.innerHTML = '<h3>' + symTitle + '</h3>';
        var sChips = document.createElement('div'); sChips.className = 'pd-spec-chips';
        symKeys.forEach(function (sym) {
          var info = symMap[sym];
          var sb = document.createElement('button'); sb.type = 'button'; sb.className = 'pd-spec-chip pd-sym-chip';
          var glyph = (window.pdIcons && info.icon) ? window.pdIcons.svg(info.icon, info.plat) : '';
          sb.innerHTML = glyph + '<span>' + esc(sym) + '</span>';
          sb.title = 'Click to copy ' + info.kind + ': ' + sym;
          sb.addEventListener('click', function () { copyText(sym, 'Copied ' + info.kind + ': ' + sym); });
          sChips.appendChild(sb);
        });
        sSec.appendChild(sChips);
        panel.appendChild(sSec);
      }
    }

    /* Build tips */
    specPlats.forEach(function (sp) {
      var n = active.notes && active.notes[sp];
      if (n && n.tips && n.tips.length) {
        var tipSec = document.createElement('div'); tipSec.className = 'pd-spec-sec';
        tipSec.innerHTML = '<h3>' + (specPlats.length > 1 ? esc((PLATFORM_NAME[sp] || sp) + ' · ') : '') + 'Build tips</h3><ul class="pd-spec-tips">' + n.tips.map(function (tip) { return '<li>' + esc(tip) + '</li>'; }).join('') + '</ul>';
        panel.appendChild(tipSec);
      }
    });

    focusWrap.appendChild(panel);
  }
  function render() {
    normalise(); controls();
    history.replaceState(null, '', '#' + Object.keys(state).map(function (k) { return k + '=' + encodeURIComponent(state[k]); }).join('&'));
    stage.innerHTML = ''; stage.style.zoom = state.z; stage.setAttribute('data-annotations', state.an);
    document.body.setAttribute('data-view', state.v);
    document.body.setAttribute('data-screen-mode', state.sm);
    if (state.v === 'flow') { renderFlow(); legend.innerHTML = ''; return; }
    if (state.v === 'components') { renderComponents(); legend.innerHTML = ''; return; }
    if (state.v === 'palette' || state.v === 'system') { wirePaletteSwatches(); legend.innerHTML = ''; return; }
    if (state.v === 'screens' && state.sm !== 'gallery') { renderFocus(); annotate(focusWrap); return; }
    var shown = inView().filter(function (s) { return state.s === 'all' || s.id === state.s; });
    shown.forEach(function (s) {
      var list = s.states || ['default'];
      var st = screenStates[s.id] && list.indexOf(screenStates[s.id]) >= 0 ? screenStates[s.id] : (list.indexOf(state.st) >= 0 ? state.st : list[0]);
      conditions().forEach(function (c) { c.st = st; stage.appendChild(frame(s, c)); });
    });
    annotate(stage);
  }

  /* ---------------------------------------------------------------------------------------------- annotations */
  var INTERACTIVE = 'button, a[href], input, select, textarea, [role="button"], [role="switch"], [role="tab"], [role="checkbox"], [role="radio"], [role="menuitem"], [data-hit]';
  function annotate(root) {
    root = root || stage;
    legend.innerHTML = '';
    $$('.pd-note, .pd-a11y-badge, .pd-a11y-box', root).forEach(function (n) { n.remove(); });
    if (state.an === 'native') {
      var rows = {};
      $$('.pd-screen [data-native], .pd-screen [data-library], .pd-screen [data-custom]', root).forEach(function (el) {
        var custom = el.hasAttribute('data-custom'), lib = el.hasAttribute('data-library');
        var name = custom ? 'Custom: ' + (el.getAttribute('data-component') || el.className) : (lib ? 'Library: ' + el.getAttribute('data-library') : el.getAttribute('data-native'));
        var key = el.closest('.pd-device').getAttribute('data-platform') + '|' + name;
        rows[key] = rows[key] || { name: name, custom: custom, why: el.getAttribute('data-custom'), doc: el.getAttribute('data-doc'), n: 0 };
        rows[key].n++;
        el.setAttribute('title', name + (custom ? ' — ' + el.getAttribute('data-custom') : ''));
      });
      var html = '<h2>Native components on this page</h2><ul>';
      Object.keys(rows).sort().forEach(function (k) {
        var r = rows[k];
        html += '<li class="' + (r.custom ? 'pd-custom' : '') + '"><b>' + esc(r.name) + '</b> × ' + r.n + (r.custom ? ' — not native: ' + esc(r.why || 'no reason given') : '') + (r.doc && /^https:\/\//.test(r.doc) ? ' · <a href="' + esc(r.doc) + '">documentation</a>' : '') + '</li>';
      });
      legend.innerHTML = html + '</ul>';
    }
    if (state.an === 'hit') {
      $$('.pd-device', root).forEach(function (fig) {
        var screenEl = $('.pd-screen', fig) || fig;
        var min = (MIN_HIT[fig.getAttribute('data-platform')] || [0])[0], box = fig.getBoundingClientRect(), z = +state.z || 1;
        $$(INTERACTIVE, screenEl).forEach(function (el) {
          var target = el.matches('input, textarea, select') ? (el.closest('label, .ios-row, .ios-field, .ios-search, .md-field, .md-search, .mac-field, .mac-search, .mac-group-row') || el) : el;
          var r = target.getBoundingClientRect(); if (!r.width) return;
          var n = document.createElement('span'); n.className = 'pd-note' + (min && (r.width / z < min - .5 || r.height / z < min - .5) ? ' pd-bad' : '');
          n.style.cssText = 'left:' + (r.left - box.left) / z + 'px;top:' + (r.top - box.top) / z + 'px;width:' + r.width / z + 'px;height:' + r.height / z + 'px';
          n.textContent = Math.round(r.width / z) + '×' + Math.round(r.height / z);
          fig.appendChild(n);
        });
      });
    }
    if (state.an === 'a11y') {
      var orderHtml = '';
      $$('.pd-device', root).forEach(function (fig) {
        var screenEl = $('.pd-screen', fig) || fig, box = fig.getBoundingClientRect(), z = +state.z || 1;
        var platLabel = PLATFORM_NAME[fig.getAttribute('data-platform')] || fig.getAttribute('data-platform');
        var seq = [], idx = 0;
        $$('h1, h2, h3, ' + INTERACTIVE, screenEl).forEach(function (el) {
          var r = el.getBoundingClientRect(); if (!r.width || !r.height) return;
          idx++;
          var role = el.getAttribute('role') || (/^H[1-3]$/.test(el.tagName) ? 'heading' : (el.tagName === 'INPUT' ? 'text field' : 'button'));
          var label = (el.getAttribute('aria-label') || el.textContent || el.getAttribute('placeholder') || '').trim().replace(/\s+/g, ' ').slice(0, 60);
          var boxEl = document.createElement('span'); boxEl.className = 'pd-a11y-box';
          boxEl.style.cssText = 'left:' + (r.left - box.left) / z + 'px;top:' + (r.top - box.top) / z + 'px;width:' + r.width / z + 'px;height:' + r.height / z + 'px';
          var badge = document.createElement('span'); badge.className = 'pd-a11y-badge';
          badge.style.cssText = 'left:' + (r.left - box.left) / z + 'px;top:' + (r.top - box.top) / z + 'px';
          badge.textContent = String(idx);
          fig.appendChild(boxEl); fig.appendChild(badge);
          seq.push('<li><b>#' + idx + ' [' + esc(role) + ']</b> ' + (label ? '“' + esc(label) + '”' : '<span class="pd-note-missing">missing accessible label</span>') + '</li>');
        });
        if (seq.length) orderHtml += '<h2>Screen reader order · ' + esc(platLabel) + ' (' + (platLabel === 'Android' ? 'TalkBack' : 'VoiceOver') + ')</h2><ul>' + seq.join('') + '</ul>';
      });
      legend.innerHTML = orderHtml;
    }
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ---------------------------------------------------------------------------------------------------- audit */
  function rgba(str) {
    var m = /rgba?\(([^)]+)\)/.exec(str);
    if (m) { var p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; }
    m = /color\(srgb\s+([^)]+)\)/.exec(str);
    if (m) { var q = m[1].split(/[\s\/]+/).filter(Boolean).map(parseFloat); return [q[0] * 255, q[1] * 255, q[2] * 255, q.length > 3 ? q[3] : 1]; }
    return null;
  }
  function over(top, bottom) { var a = top[3] + bottom[3] * (1 - top[3]); if (!a) return [0, 0, 0, 0]; return [0, 1, 2].map(function (i) { return (top[i] * top[3] + bottom[i] * bottom[3] * (1 - top[3])) / a; }).concat([a]); }
  function lum(c) { var f = function (v) { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); }
  function ratio(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }
  function gradientStops(bgImg) {
    var out = [], m, re = /rgba?\([^)]+\)|color\(srgb\s+[^)]+\)/g;
    while ((m = re.exec(bgImg)) !== null) { var c = rgba(m[0]); if (c && c[3] > 0) out.push(c); }
    return out;
  }
  function backdrop(el, root) {
    var layers = [], unknown = false, gradStops = null, node = el;
    while (node && node.nodeType === 1) {
      var cs = getComputedStyle(node);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') {
        if (/gradient\(/i.test(cs.backgroundImage) && !/url\(/i.test(cs.backgroundImage)) {
          var stops = gradientStops(cs.backgroundImage);
          if (stops.length) { gradStops = gradStops || stops; } else unknown = true;
        } else {
          unknown = true;
        }
      }
      /* the kit draws some fills on ::before (a 40 dp button inside its 48 dp target): count that layer too */
      var ps = getComputedStyle(node, '::before'), pc = ps.content !== 'none' && ps.position === 'absolute' ? rgba(ps.backgroundColor) : null;
      if (pc && pc[3] > 0) { layers.push(pc); if (pc[3] >= 1 && !unknown && !gradStops) break; }
      var c = rgba(cs.backgroundColor); if (c && c[3] > 0) { layers.push(c); if (c[3] >= 1 && !unknown && !gradStops) break; }
      if (node === root) break; node = node.parentElement;
    }
    var base = [255, 255, 255, 1];
    for (var i = layers.length - 1; i >= 0; i--) base = over(layers[i], base);
    if (gradStops) {
      var bgs = gradStops.map(function (st) {
        var b = over(st, base);
        for (var j = layers.length - 1; j >= 0; j--) b = over(layers[j], b);
        return b;
      });
      return { color: bgs[0], colors: bgs, unknown: unknown };
    }
    return { color: base, colors: [base], unknown: unknown };
  }
  function visible(el) { if (!el.getClientRects().length) return false; var cs = getComputedStyle(el); return cs.visibility !== 'hidden' && +cs.opacity > 0.01; }
  function hasOwnText(el) { for (var n = el.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && n.nodeValue.trim()) return true; return false; }
  function sig(el) {
    var t = (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40);
    return el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '') + (el.getAttribute('data-native') ? ' [' + el.getAttribute('data-native') + ']' : '') + (t ? ' “' + t + '”' : '');
  }
  function sigKey(el) { return el.tagName + '.' + (typeof el.className === 'string' ? el.className : '') + '|' + (el.getAttribute('data-native') || '') + '|' + (el.getAttribute('data-t') || el.getAttribute('data-t-attr') || (el.children.length ? '' : (el.textContent || '').trim().slice(0, 40))); }
  function inspect(fig, add, notes) {
    var platform = fig.getAttribute('data-platform'), root = $('.pd-screen', fig), box = root.getBoundingClientRect(), hit = MIN_HIT[platform] || [0, 0];
    if (fig.hasAttribute('data-missing')) { add('missing-design', 'P1', root, 'the page has no template for this screen on this platform'); return; }
    var sys = {}, fs = getComputedStyle(fig);
    ['red', 'orange', 'yellow', 'green', 'mint', 'teal', 'cyan', 'blue', 'indigo', 'purple', 'pink', 'brown'].forEach(function (name) { var v = fs.getPropertyValue('--sys-' + name).replace(/\s/g, ''); if (v) sys[v] = name; });
    var all = $$('.pd-content *', fig).filter(visible);
    var texts = all.filter(hasOwnText), controls = all.filter(function (el) { return el.matches(INTERACTIVE); });
    texts.forEach(function (el) {
      var cs = getComputedStyle(el), fg = rgba(cs.color), bg = backdrop(el, root);
      if (bg.unknown) { notes.gradients = (notes.gradients || 0) + 1; }
      else if (fg && !el.closest('[disabled], [aria-disabled="true"]')) {   /* inactive controls are exempt */
        /* HIG Accessibility: 4.5 up to 17 pt, 3 from 18 pt or in bold. Android and WCAG: 3 from 24 px, or 18.66 px bold. */
        var size = parseFloat(cs.fontSize), bold = parseInt(cs.fontWeight, 10) >= 700;
        var need = (platform === 'android' ? (size >= 24 || (size >= 18.66 && bold)) : (size >= 18 || bold)) ? 3 : 4.5;
        var r = Math.min.apply(null, (bg.colors || [bg.color]).map(function (b) { return ratio(over(fg, b), b); })), own = sys[cs.color.replace(/\s/g, '')];
        if (r < need - 0.005) {
          if (own) add('contrast-system-colour', 'P2', el, r.toFixed(2) + ' : 1, needs ' + need + ': this is the platform\'s own ' + own + ', which the system raises under Increase Contrast; use a product colour that passes where everyone must read it');
          else add('contrast', r < 3 ? 'P0' : 'P1', el, r.toFixed(2) + ' : 1, needs ' + need);
        }
      }
      var ox = cs.overflowX !== 'visible', clippedX = ox && el.scrollWidth - el.clientWidth > 1, clippedY = cs.overflowY !== 'visible' && el.scrollHeight - el.clientHeight > 1;
      if ((clippedX || clippedY) && cs.overflowY !== 'auto' && cs.overflowY !== 'scroll') {
        var inControl = el.closest(INTERACTIVE), title = el.matches('.ios-nav-title, .md-appbar-title, .mac-title, .ios-tab span, .md-nav-item span, .mac-source span');
        if (title) add('title-truncated', 'P2', el, 'a title or a tab label that does not fit and ends in an ellipsis: shorten it');
        else if (!el.hasAttribute('data-truncate')) add('text-cut', inControl ? 'P0' : 'P1', el, 'the text does not fit and is cut');
        else if (inControl) add('label-truncated', 'P1', el, 'a control\'s label is shortened with an ellipsis');
      }
      var r2 = el.getBoundingClientRect(), lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.3;
      if ((el.textContent || '').trim().length > 8 && r2.width < parseFloat(cs.fontSize) * 3.2 && r2.height > lh * 3.5) add('text-squeezed', 'P1', el, 'the text is squeezed into a column a few letters wide: stack the row or give the text the full width');
      if (r2.right > box.right + 1.5 || r2.left < box.left - 1.5) { if (!el.closest('[data-scroll-x]')) add('off-screen', 'P1', el, 'extends past the screen\'s edge'); }
    });
    if (hit[0]) controls.forEach(function (el) {
      if (el.closest('p, [data-inline]')) return;
      var target = el.matches('input, textarea, select') ? (el.closest('label, .ios-row, .ios-field, .ios-search, .md-field, .md-search, .mac-field, .mac-search, .mac-group-row') || el) : el;
      var r = target.getBoundingClientRect(), w = Math.round(r.width), h = Math.round(r.height);
      if (w < hit[1] || h < hit[1]) add('touch-target', 'P1', el, w + ' × ' + h + ', under the platform\'s minimum of ' + hit[1] + ' × ' + hit[1]);
      else if (w < hit[0] || h < hit[0]) add('touch-target-small', 'P2', el, w + ' × ' + h + ', under the platform\'s default of ' + hit[0] + ' × ' + hit[0]);
    });
    controls.forEach(function (el) {
      var named = (el.textContent || '').trim() || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.getAttribute('title') || (el.labels && el.labels.length);
      if (!named) add('no-label', 'P1', el, 'a control with no text and no accessibility label');
    });
    var blocks = texts.concat(controls).filter(function (el, i, a) { return a.indexOf(el) === i; });
    var layer = function (el) { var p = el.closest('[data-presentation], [data-bar], [data-floating]'); return p || null; };
    for (var i = 0; i < blocks.length; i++) for (var j = i + 1; j < blocks.length; j++) {
      var a = blocks[i], b = blocks[j];
      if (a.contains(b) || b.contains(a) || layer(a) !== layer(b) || a.hasAttribute('data-overlap-ok') || b.hasAttribute('data-overlap-ok')) continue;
      var ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
      var w = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left), h = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (w > 2 && h > 2) add('overlap', 'P1', a, 'overlaps ' + sig(b));
    }
    $$('[data-bar]', fig).filter(visible).forEach(function (el) {
      var items = $$('[data-bar-item]', el).filter(visible), max = +(el.getAttribute('data-bar-max') || 0);
      if (el.scrollWidth - el.clientWidth > 1) add('bar-crowded', 'P1', el, 'the bar\'s items do not fit: move the least used into an overflow menu');
      else if (max && items.length > max) add('bar-crowded', 'P1', el, items.length + ' items where the platform takes ' + max + ': move the rest into an overflow menu');
    });
    $$('[data-presentation]', fig).filter(visible).forEach(function (el) {
      var kind = el.getAttribute('data-presentation'), button = $$('[data-dismiss]', el).filter(visible).length, by = el.getAttribute('data-dismiss-by');
      if (el.scrollHeight - el.clientHeight > 8 && getComputedStyle(el).overflowY === 'hidden') add('presentation-clipped', 'P1', el, 'the ' + kind + ' is shorter than its content and cuts it: let it grow or scroll, or give it a larger size');
      if (!button && !by) add('no-way-out', 'P0', el, 'a ' + kind + ' with no way to close it: add the platform\'s Cancel, Close or Done, or say how it is dismissed');
      else if (!button && $$('input, textarea, select', el).length) add('no-way-out', 'P1', el, 'a ' + kind + ' with fields and no Cancel or Done button');
    });
    $$('[data-role="destructive"]', fig).filter(visible).forEach(function (el) {
      var peers = $$(INTERACTIVE, el.parentElement).filter(function (p) { return p !== el && visible(p) && p.getAttribute('data-role') !== 'destructive'; });
      var same = peers.some(function (p) { var x = getComputedStyle(p), y = getComputedStyle(el); return x.color === y.color && x.backgroundColor === y.backgroundColor; });
      if (same) add('destructive-looks-like-the-rest', 'P1', el, 'a destructive action drawn like its neighbours: use the platform\'s destructive role');
      if (!el.hasAttribute('data-confirm') && !el.hasAttribute('data-undo')) add('destructive-unguarded', 'P1', el, 'say how it is confirmed (data-confirm) or undone (data-undo)');
    });
    var primaries = $$('[data-prominence="primary"]', fig).filter(visible).filter(function (el) { return !el.closest('[data-presentation]'); });
    if (primaries.length > 1) add('two-primary-actions', 'P1', primaries[1], primaries.length + ' primary actions on one screen');
    $$('[data-component]', fig).filter(visible).forEach(function (el) {
      if (!el.hasAttribute('data-native') && !el.hasAttribute('data-library') && !el.hasAttribute('data-custom')) add('unmapped-component', 'P1', el, 'no native/library component named (data-native / data-library) and not declared custom (data-custom)');
      if (el.hasAttribute('data-custom') && /^(navigation-bar|tab-bar|toolbar|sidebar|sheet|alert|dialog|inspector|menu|app-bar|navigation-rail|bottom-sheet|snackbar|popover|split-view)$/.test(el.getAttribute('data-component'))) add('custom-chrome', 'P0', el, 'the platform has its own ' + el.getAttribute('data-component') + ': use it');
    });
    $$('[data-missing-component]', fig).forEach(function (el) { add('component-missing', 'P1', el, 'the component “' + el.getAttribute('data-missing-component') + '” is not defined for this platform: define its <template data-component> in design.html'); });
    $$('.pd-content [data-t^="{"], .pd-content [data-icon^="{"]', fig).forEach(function (el) { add('component-argument-missing', 'P1', el, 'a component was used without the parameter ' + (el.getAttribute('data-t') || el.getAttribute('data-icon')) + ': pass it in data-with'); });
    texts.forEach(function (el) { var m = /\{[a-zA-Z][\w-]*\}/.exec(el.textContent || ''); if (m) add('component-argument-missing', 'P1', el, 'unfilled parameter ' + m[0] + ' rendered in text: pass it in data-with or data-sample'); });
    $$('[data-status]', fig).filter(visible).forEach(function (el) { if (!(el.textContent || '').trim() && !el.getAttribute('aria-label')) add('colour-alone', 'P1', el, 'a state shown by colour alone: add its word or symbol'); });
    $$('.pd-content [style]', fig).forEach(function (el) { if (/(margin|padding|border)-(left|right)|(^|;)\s*(left|right)\s*:|text-align:\s*(left|right)/.test(el.getAttribute('style'))) add('physical-direction', 'P2', el, 'left/right in a style: use start/end so right-to-left flips'); });
    if (fig.getAttribute('data-motion') === 'reduced' && fig.getAnimations) {
      var moving = fig.getAnimations({ subtree: true }).filter(function (an) { return an.playState === 'running'; });
      if (moving.length) add('motion-not-reduced', 'P1', moving[0].effect && moving[0].effect.target || root, 'something still animates under Reduce Motion');
    }
  }
  function plan(scope) {
    var list = [];
    (scope && scope.platforms || platforms).forEach(function (p) {
      var devs = devicesFor(p), def = device(p, '')[0], small = devs.slice().sort(function (a, b) { return a[2] - b[2]; })[0][0], sizes = sizesFor(p), big = sizes[sizes.length - 1] || '';
      var base = { p: p, d: def, a: 'light', t: defaultSize(p), l: languages[0], c: 'standard', m: 'on', tr: 'on' };
      var vary = function (o) { var c = {}; Object.keys(base).forEach(function (k) { c[k] = base[k]; }); Object.keys(o).forEach(function (k) { c[k] = o[k]; }); list.push(c); };
      vary({}); vary({ a: 'dark' }); vary({ c: 'increased' }); vary({ a: 'dark', c: 'increased' }); vary({ m: 'reduced', tr: 'reduced' });
      if (big) vary({ t: big });
      languages.slice(1).concat(['long', 'rtl']).forEach(function (l) { vary({ l: l }); });
      devs.forEach(function (d) { if (d[0] !== def) vary({ d: d[0] }); });
      vary({ d: small, t: big, l: 'long', a: 'dark' });
    });
    return list;
  }
  function audit(scope) {
    var before = JSON.stringify(state), found = {}, notes = {}, renders = 0;
    state.z = '1'; state.an = 'off'; stage.style.zoom = '1';
    return new Promise(function (resolve) {
      var jobs = [];
      plan(scope).forEach(function (c) { screens.filter(function (s) { return !isSystem(s); }).forEach(function (s) { (s.states || ['default']).forEach(function (st) { jobs.push([s, c, st]); }); }); });
      var total = jobs.length;
      (function step() {
        var until = performance.now() + 40;
        while (jobs.length && performance.now() < until) {
          var job = jobs.shift(), c = Object.assign({}, job[1], { st: job[2] });
          stage.innerHTML = ''; var fig = frame(job[0], c); stage.appendChild(fig); renders++;
          inspect(fig, function (check, severity, el, detail) {
            var key = [check, c.p, job[0].id, sigKey(el)].join('|');
            var where = job[2] + ' · ' + c.a + (c.c === 'increased' ? ' · increased contrast' : '') + (c.t !== defaultSize(c.p) ? ' · text ' + c.t : '') + (c.l !== languages[0] ? ' · ' + c.l : '') + ' · ' + c.d;
            if (!found[key]) found[key] = { check: check, severity: severity, platform: c.p, screen: job[0].id, element: sig(el), detail: detail, where: [where], count: 1 };
            else { found[key].count++; if (found[key].where.length < 3) found[key].where.push(where); if (severity < found[key].severity) found[key].severity = severity; }
          }, notes);
        }
        if (jobs.length) return setTimeout(step, 0);
        var findings = Object.keys(found).map(function (k) { return found[k]; }).sort(function (a, b) { return a.severity < b.severity ? -1 : a.severity > b.severity ? 1 : a.check < b.check ? -1 : 1; });
        var counts = { P0: 0, P1: 0, P2: 0, P3: 0 }; findings.forEach(function (f) { counts[f.severity]++; });
        var notChecked = ['how it looks: read the screenshots yourself', 'the order VoiceOver and TalkBack read things in', 'whether each label says the right thing', 'gestures, keyboards and what the system draws (see the page\'s limits)'];
        if (notes.gradients) notChecked.push('contrast of ' + notes.gradients + ' texts over a gradient or image');
        if ($('[data-type-table="approximate"]', stage)) notChecked.push('Dynamic Type used approximate factors: kit/data.js has no Apple type table');
        var missingOneState = screens.filter(function (s) { return !isSystem(s) && (s.states || []).length < 2 && s.presentation !== 'dialog' && s.presentation !== 'alert' && !s.singleState; }).map(function (s) { return s.id; });
        if (missingOneState.length) findings.unshift({ check: 'only-one-state', severity: 'P1', platform: '*', screen: missingOneState.join(', '), element: '', detail: 'only one state is designed: add empty, loading and error where the screen can be in them', where: [], count: missingOneState.length }), counts.P1++;
        screens.forEach(function (s) {
          if (isSystem(s)) return;
          var lacking = platforms.filter(function (p) { var n = s.notes && s.notes[p]; return !(n && n.structure && n.tips && n.tips.length); });
          if (lacking.length) { findings.unshift({ check: 'screen-notes-missing', severity: 'P1', platform: lacking.join(', '), screen: s.id, element: '', detail: 'no notes for whoever builds it: say which native structure the screen is and give the tips, in "notes" in the configuration', where: [], count: lacking.length }); counts.P1++; }
        });
        var result = { kit: KIT, renders: renders, pass: counts.P0 === 0 && counts.P1 === 0, counts: counts, findings: findings, notChecked: notChecked };
        window.pdAuditResult = result;
        Object.assign(state, JSON.parse(before)); render(); report(result); resolve(result);
      })();
    });
  }
  function report(r) {
    var out = document.getElementById('pd-audit-result') || document.body.appendChild(Object.assign(document.createElement('script'), { type: 'application/json', id: 'pd-audit-result' }));
    out.textContent = JSON.stringify(r);
  }

  /* ----------------------------------------------------------------------------------------------------- boot */
  function boot() {
    var host = $('#pd') || document.body.appendChild(Object.assign(document.createElement('div'), { id: 'pd', className: 'pd-shell' }));
    host.classList.add('pd-shell');
    host.insertAdjacentHTML('afterbegin',
      '<header class="pd-topbar">' +
        '<div class="pd-brand"><h1>' + esc(cfg.product || document.title) + '</h1></div>' +
        '<nav class="pd-nav-tabs" id="pd-nav-tabs" role="tablist" aria-label="Primary views"></nav>' +
        '<div class="pd-top-right" id="pd-top-right"></div>' +
      '</header>' +
      '<div class="pd-subbar" id="pd-subbar"></div>' +
      '<section class="pd-flow-wrap" id="pd-flow"></section>' +
      '<section class="pd-comp-wrap" id="pd-comp"></section>' +
      '<section class="pd-focus-wrap" id="pd-focus"></section>' +
      '<main class="pd-scroller"><div class="pd-stage" id="pd-stage"></div></main>' +
      '<section class="pd-legend" id="pd-legend"></section>' +
      '<div class="pd-drawer-scrim" id="pd-drawer-scrim"></div>' +
      '<aside class="pd-drawer" id="pd-drawer" role="dialog" aria-label="Design Inspector">' +
        '<div class="pd-drawer-head"><h2>Inspector</h2><button type="button" class="pd-btn-studio" id="pd-drawer-close" aria-label="Close inspector">Close</button></div>' +
        '<div class="pd-drawer-body" id="pd-drawer-body"></div>' +
      '</aside>' +
      '<div class="pd-toast" id="pd-toast" role="status" aria-live="polite"></div>' +
      '<svg aria-hidden="true" style="position:absolute;width:0;height:0;overflow:hidden"><defs>' +
        '<filter id="pd-cvd-protanopia"><feColorMatrix type="matrix" values="0.567,0.433,0,0,0 0.558,0.442,0,0,0 0,0.242,0.758,0,0 0,0,0,1,0"/></filter>' +
        '<filter id="pd-cvd-deuteranopia"><feColorMatrix type="matrix" values="0.625,0.375,0,0,0 0.7,0.3,0,0,0 0,0.3,0.7,0,0 0,0,0,1,0"/></filter>' +
        '<filter id="pd-cvd-tritanopia"><feColorMatrix type="matrix" values="0.95,0.05,0,0,0 0,0.433,0.567,0,0 0,0.475,0.525,0,0 0,0,0,1,0"/></filter>' +
      '</defs></svg>');
    topNav = $('#pd-nav-tabs'); topRight = $('#pd-top-right'); subBar = $('#pd-subbar');
    drawerBody = $('#pd-drawer-body'); drawerEl = $('#pd-drawer'); drawerScrim = $('#pd-drawer-scrim');
    flowWrap = $('#pd-flow'); compWrap = $('#pd-comp'); focusWrap = $('#pd-focus'); stage = $('#pd-stage'); legend = $('#pd-legend'); toastEl = $('#pd-toast');
    drawerScrim.addEventListener('click', function () { setInspector(false); });
    $('#pd-drawer-close').addEventListener('click', function () { setInspector(false); });
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && inspectorOpen) setInspector(false); });
    var sysSec = document.querySelector('section.pd-sys');
    if (sysSec) subBar.insertAdjacentElement('afterend', sysSec);
    matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function () { if (state.a === 'auto') render(); });
    render();
  }
  window.pd = { version: KIT, state: state, render: render, audit: audit, plan: plan, text: text };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
