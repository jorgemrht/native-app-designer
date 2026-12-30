/* Draws structure.html from its #structure block: each platform's own arrangement, in grey blocks.
   A frame: label, note, platform (ios, ipados, macos, tvos, watchos, android), size ("medium" or "wide" for a medium or expanded Android window or a tablet, "narrow" for a small Mac window),
   bar { title, leading: [], trailing: [] }, nav { kind: tabs | bar | rail | sidebar, items, selected, search (a sidebar's field: its word) }, body or panes [{ body, title, narrow }]
   (list, grid, form, detail, canvas; form takes fields: [], list takes rows: [] with their words), action (a floating button on Android, the bottom button elsewhere),
   leading and trailing hold icons (plus, back, close, search, more, check, share, sidebar, inspector, filter, edit, person, settings); any other word is a text button.
   mark: what to outline (an icon's name, "action", "nav"). */
(() => {
  const spec = JSON.parse(document.getElementById('structure').textContent);
  document.title = spec.title;
  const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const PATHS = { inspector: 'M3 4h12v10H3zM11 4v10', plus: 'M9 3v12M3 9h12', back: 'M11 3 5 9l6 6', arrow: 'M15 9H3M8 4 3 9l5 5', close: 'M4 4l10 10M14 4 4 14', search: 'M8 13A5 5 0 1 0 8 3a5 5 0 0 0 0 10ZM12 12l4 4', more: 'M4 9h.01M9 9h.01M14 9h.01', check: 'M3 10l4 4 8-9', share: 'M9 11V2M6 5l3-3 3 3M4 9v7h10V9', sidebar: 'M2 4h14v10H2zM7 4v10', filter: 'M3 5h12M5 9h8M7 13h4', edit: 'M3 15l1-4 8-8 3 3-8 8Z', person: 'M9 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM3 16c0-3 3-5 6-5s6 2 6 5', settings: 'M3 5h12M3 13h12M6 3v4M12 11v4' };
  const svg = (n) => `<svg viewBox="0 0 18 18" aria-hidden="true"><path d="${PATHS[n] || PATHS.more}"/></svg>`;
  const lines = '<span class="ln"></span><span class="ln"></span>';
  const BODY = {
    list: (p, first) => (p.rows || Array.from({ length: 9 }, () => '')).map((t, i) => `<div class="row${first && !i ? ' on' : ''}"><i></i><div>${t ? `<em>${esc(t)}</em>` : lines}</div></div>`).join(''),
    grid: () => `<div class="grid">${'<i></i>'.repeat(9)}</div>`,
    form: (p) => (p.fields || ['', '', '']).map((x) => `<div class="field">${esc(x)}</div>`).join(''),
    detail: () => `<span class="hero"></span>${lines}`,
    canvas: () => '<div class="canvas"></div>'
  };
  const frame = (f) => {
    const P = f.platform, mid = f.size === 'medium' ? ' mid' : '', wide = mid || f.size === 'wide', box = { macos: 'window', tvos: 'tv', watchos: 'watch', ipados: 'pad' }[P] || (wide ? 'pad' : 'phone');
    const mark = (n) => ((f.mark || []).includes(n) ? ' marked' : ''), bar = f.bar || {}, nav = f.nav || {}, panes = f.panes || [{ body: f.body || 'list', fields: f.fields, rows: f.rows }];
    const icons = (a) => (a || []).map((n) => !PATHS[n] ? `<span class="tx${mark(n)}">${esc(n)}</span>` : `<span class="ic${mark(n)}">${svg(n === 'back' && P === 'android' ? 'arrow' : n)}</span>`).join('');
    const items = (tag) => (nav.items || []).map((t, i) => `<span class="${i === (nav.selected || 0) ? 'on' : ''}">${tag}${esc(t)}</span>`).join('');
    const fab = f.action && P === 'android' ? `<span class="fab${mark('action')}">${svg('plus')}<em>${esc(f.action)}</em></span>` : '';
    const head = f.bar ? `<div class="bar">${P === 'macos' ? '<span class="lights"><i></i><i></i><i></i></span>' : ''}<span class="edge">${icons(bar.leading)}</span><span class="title">${esc(bar.title)}</span><span class="edge end">${icons(bar.trailing)}</span></div>` : '';
    const tabs = nav.kind === 'tabs' ? `<div class="nav tabs${mark('nav')}">${items('<i></i>')}</div>` : '', above = P === 'ipados' || P === 'tvos';
    const side = nav.kind === 'rail' ? `<div class="nav rail${mark('nav')}">${fab}${items('<i></i>')}</div>` : nav.kind === 'sidebar' ? `<div class="side${mark('nav')}">${nav.search ? `<div class="field find">${svg('search')}${esc(nav.search)}</div>` : ''}${items('')}</div>` : '';
    const body = panes.map((p, i) => `<div class="pane${p.narrow || (panes.length > 1 && !i && p.body === 'list') ? ' narrow' : ''}">${p.title ? `<b>${esc(p.title)}</b>` : ''}${(BODY[p.body] || BODY.list)(p, panes.length > 1 && !i)}</div>`).join('');
    const dock = f.action && P !== 'android' ? `<div class="dock"><b class="${mark('action').trim()}">${esc(f.action)}</b></div>` : '';
    return `<figure><figcaption class="cap-${box}${f.size === 'narrow' ? ' slim' : mid}"><b>${esc(f.label)}</b><span>${esc(f.note)}</span></figcaption><div class="f ${box} ${P}${f.size === 'narrow' ? ' slim' : mid}">${box === 'window' ? '' : '<div class="top"></div>'}${above ? tabs : ''}${nav.kind === 'rail' ? `<div class="main">${side}<div class="col">${head}` : head}` +
      `<div class="main">${nav.kind === 'rail' ? '' : side}<div class="pane-wrap main" style="position:relative">${body}${nav.kind === 'rail' ? '' : fab}</div></div>${nav.kind === 'rail' ? '</div></div>' : ''}${dock}${above ? '' : tabs}${nav.kind === 'bar' ? `<div class="nav navbar${mark('nav')}">${items('<i></i>')}</div>` : ''}${P === 'android' ? '<div class="home"></div>' : ''}</div></figure>`;
  };
  document.body.innerHTML = `<div class="head"><div><h1>${esc(spec.title)}</h1><p>${esc(spec.lead)}</p></div><button type="button">${esc(spec.dark || 'Dark')}</button></div><div class="frames">${spec.frames.map(frame).join('')}</div>`;
  const root = document.documentElement, button = document.querySelector('button');
  const show = (dark) => { root.classList.toggle('dark', dark); button.textContent = dark ? spec.light || 'Light' : spec.dark || 'Dark'; };
  show(location.hash === '#dark');
  button.onclick = () => show(!root.classList.contains('dark'));
})();
