/* native-app-designer kit · options.html: the designs (rows) by the palettes (columns), on the main screens, to choose by
   looking. Each design is drawn once and each palette is a set of values, so three drawings give nine pictures. */
(function () {
  'use strict';
  var pd = window.pd, cfg = pd && pd.config; if (!cfg || !cfg.options) { console.error('options: "options" is missing in #pd-config'); return; }
  var O = cfg.options, D = O.designs || [], P = O.palettes || [], S = cfg.screens || [], base = (cfg.languages || ['en'])[0], es = /^es/.test(base);
  var T = es ? { design: 'Diseño', palette: 'Paleta', look: 'Aspecto', light: 'Claro', dark: 'Oscuro', platform: 'Plataforma', wins: 'Gana', costs: 'Cuesta', who: 'Para quien', rec: 'Recomendado', ok: 'Contraste correcto', bad: ' por corregir', screens: 'Las pantallas de', measuring: 'Midiendo…' }
             : { design: 'Design', palette: 'Palette', look: 'Appearance', light: 'Light', dark: 'Dark', platform: 'Platform', wins: 'Wins', costs: 'Costs', who: 'For', rec: 'Recommended', ok: 'Contrast passes', bad: ' to fix', screens: 'The screens of', measuring: 'Measuring…' };
  var NAMES = { ios: 'iPhone', ipados: 'iPad', macos: 'Mac', tvos: 'Apple TV', watchos: 'Apple Watch', android: 'Android' }, platforms = cfg.platforms || ['ios'];
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var rec = O.recommended || {}, st = { d: rec.design || (D[0] || {}).id, c: rec.palette || (P[0] || {}).id, a: 'light', p: platforms[0] }, measured = {};
  location.hash.replace(/^#/, '').split('&').forEach(function (kv) { var i = kv.indexOf('='), k = kv.slice(0, i); if (i > 0 && k in st) st[k] = decodeURIComponent(kv.slice(i + 1)); });

  var css = ''; P.forEach(function (p) { ['light', 'dark'].forEach(function (a) { var v = (p.colors || {})[a] || {}; css += '[data-palette="' + p.id + '"][data-appearance="' + a + '"]{' + Object.keys(v).map(function (k) { return '--color-' + k + ':' + v[k]; }).join(';') + '}\n'; }); });
  document.head.appendChild(Object.assign(document.createElement('style'), { textContent: css }));

  function fig(d, c, s, a) { var f = pd.frame(s, { p: st.p, a: a, design: d }); f.setAttribute('data-palette', c); f.setAttribute('data-design', d); f.inert = true; return f; }
  function fit(f, h) {
    var box = document.createElement('div'), off = document.createElement('div'); box.className = 'po-fit'; off.className = 'po-off'; off.appendChild(f); document.body.appendChild(off);
    var o = f.getBoundingClientRect(), r = (f.querySelector('.pd-screen') || f).getBoundingClientRect(), k = Math.min(h / r.height, 620 / r.width), rim = 14 * k;
    box.style.width = Math.ceil(r.width * k + rim * 2) + 'px'; box.style.height = Math.ceil(r.height * k + rim * 2) + 'px'; f.style.left = rim - (r.left - o.left) * k + 'px'; f.style.top = rim - (r.top - o.top) * k + 'px'; f.style.transform = 'scale(' + k + ')'; box.appendChild(f); off.remove(); return box;
  }
  function icon(d, c, a) {
    var t = document.querySelector('template[data-icon-for="' + d + '"]') || document.querySelector('template[data-icon-for="*"]'), el = document.createElement('span');
    el.className = 'po-icon'; el.setAttribute('data-palette', c); el.setAttribute('data-appearance', a); if (!t) return null; el.appendChild(t.content.cloneNode(true)); return el;
  }
  function pick(label, list, key) { return '<div class="po-pick" role="group" aria-label="' + label + '"><span>' + label + '</span>' + list.map(function (x) { return '<button type="button" data-k="' + key + '" data-v="' + esc(x[0]) + '" aria-pressed="' + (st[key] === x[0]) + '">' + esc(x[1]) + '</button>'; }).join('') + '</div>'; }
  function chips(p, a) { var v = (p.colors || {})[a] || {}, show = p.show || Object.keys(v).slice(0, 5); return '<div class="po-chips">' + show.map(function (k) { return '<i style="background:' + esc(v[k] || 'transparent') + '" title="' + esc(k + ' ' + (v[k] || '')) + '"></i>'; }).join('') + '</div>'; }
  function verdict(d, c) { var m = measured[[d, c, st.p].join('|')]; return m ? (m.length ? '<span class="po-bad">' + m.length + T.bad + '</span>' : T.ok) : T.measuring; }

  function render() {
    history.replaceState(null, '', '#' + Object.keys(st).map(function (k) { return k + '=' + encodeURIComponent(st[k]); }).join('&'));
    document.body.className = 'po'; document.body.setAttribute('data-look', st.a);
    var host = document.getElementById('po') || document.body.appendChild(Object.assign(document.createElement('div'), { id: 'po' })), y = scrollY, x = scrollX;
    host.innerHTML = '<header class="po-bar"><h1>' + esc(cfg.product || '') + '</h1>' + pick(T.design, D.map(function (d) { return [d.id, d.id.toUpperCase()]; }), 'd') + pick(T.palette, P.map(function (p) { return [p.id, p.id]; }), 'c') + pick(T.look, [['light', T.light], ['dark', T.dark]], 'a') + (platforms.length > 1 ? pick(T.platform, platforms.map(function (p) { return [p, NAMES[p] || p]; }), 'p') : '') + '</header><main><section class="po-board" id="po-board"></section><section class="po-detail" id="po-detail"></section></main>';
    var board = document.getElementById('po-board'), put = function (cls, h) { var e = document.createElement('div'); e.className = cls; e.innerHTML = h; board.appendChild(e); return e; };
    board.style.gridTemplateColumns = '220px repeat(' + P.length + ', max-content)'; put('', '');
    P.forEach(function (p) { put('po-head', '<h2>' + esc(p.id + ' · ' + p.name) + '</h2>' + (rec.palette === p.id ? '<span class="po-tag">' + T.rec + '</span>' : '') + chips(p, st.a) + '<p style="max-width:240px">' + esc(p.why) + '</p>'); });
    D.forEach(function (d) {
      put('po-side', '<h2>' + esc(d.id.toUpperCase() + ' · ' + d.name) + '</h2>' + (rec.design === d.id ? '<span class="po-tag">' + T.rec + '</span>' : '') + '<p>' + esc(d.idea) + '</p><dl><dt>' + T.wins + '</dt><dd>' + esc(d.wins) + '</dd><dt>' + T.costs + '</dt><dd>' + esc(d.costs) + '</dd><dt>' + T.who + '</dt><dd>' + esc(d['for']) + '</dd></dl>');
      P.forEach(function (p) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'po-cell'; b.setAttribute('aria-pressed', String(st.d === d.id && st.c === p.id)); b.setAttribute('aria-label', T.design + ' ' + d.id.toUpperCase() + ', ' + T.palette + ' ' + p.id);
        b.appendChild(fit(fig(d.id, p.id, S[0], st.a), 540)); var s = document.createElement('small'), ic = icon(d.id, p.id, st.a); if (ic) s.appendChild(ic); s.insertAdjacentHTML('beforeend', '<span><b>' + esc(d.id.toUpperCase() + p.id) + '</b> · <span data-verdict="' + d.id + '|' + p.id + '">' + verdict(d.id, p.id) + '</span></span>'); b.appendChild(s);
        b.addEventListener('click', function () { st.d = d.id; st.c = p.id; render(); }); board.appendChild(b);
      });
    });
    var d = D.filter(function (x) { return x.id === st.d; })[0] || D[0], p = P.filter(function (x) { return x.id === st.c; })[0] || P[0], det = document.getElementById('po-detail'); if (d && p) {
      det.innerHTML = '<h2>' + T.screens + ' ' + esc(d.id.toUpperCase() + p.id + ': ' + d.name + ', ' + p.name) + '</h2>';
      ['light', 'dark'].forEach(function (a) { var row = document.createElement('div'); row.className = 'po-row'; S.forEach(function (s) { row.appendChild(fit(fig(d.id, p.id, s, a), 760)); }); var set = document.createElement('div'); set.className = 'po-icons'; [120, 60, 29].forEach(function (n) { var ic = icon(d.id, p.id, a); if (ic) { ic.style.setProperty('--n', n + 'px'); set.appendChild(ic); } }); if (set.firstChild) row.appendChild(set); det.appendChild(row); });
    }
    scrollTo(x, y);
  }
  document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('.po-pick button'); if (!b) return; st[b.getAttribute('data-k')] = b.getAttribute('data-v'); render(); });

  function audit() {
    var out = [], off = document.createElement('div'), keep = st.p; off.className = 'po-off'; document.body.appendChild(off); document.body.classList.add('po');
    platforms.forEach(function (pf) { st.p = pf; D.forEach(function (d) { P.forEach(function (p) {
      var bad = measured[[d.id, p.id, pf].join('|')] = [];
      S.forEach(function (s) { ['light', 'dark'].forEach(function (a) { off.innerHTML = ''; var f = fig(d.id, p.id, s, a); off.appendChild(f); pd.inspect(f, function (check, severity, el, detail) { var x = { check: check, severity: severity, design: d.id, palette: p.id, platform: pf, screen: s.id, appearance: a, element: (el.textContent.trim() || el.getAttribute('class') || el.tagName).trim().slice(0, 40), detail: detail }; out.push(x); if (severity < 'P2' ) bad.push(x); }, {}); }); });
    }); }); });
    st.p = keep; off.remove(); document.querySelectorAll('[data-verdict]').forEach(function (e) { var k = e.getAttribute('data-verdict').split('|'); e.innerHTML = verdict(k[0], k[1]); });
    var counts = { P0: 0, P1: 0, P2: 0, P3: 0 }; out.forEach(function (x) { counts[x.severity]++; });
    return (window.poAuditResult = { counts: counts, renders: D.length * P.length * S.length * 2 * platforms.length, findings: out });
  }
  window.po = { state: st, render: render, audit: audit };
  function boot() { render(); document.fonts.ready.then(function () { setTimeout(audit, 60); }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
