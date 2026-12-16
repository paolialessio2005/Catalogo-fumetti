(() => {
'use strict';
const DATA = window.CATALOG_DATA;
const COMICS = DATA.comics;
const BY_ID = Object.fromEntries(COMICS.map(c => [c.id, c]));
const $ = (s, r = document) => r.querySelector(s);
const el = (h) => { const t = document.createElement('template'); t.innerHTML = h.trim(); return t.content.firstChild; };
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
const fmtDate = (d) => new Date(d + 'T00:00:00').toLocaleDateString('it-IT', { month: 'long', year: 'numeric' });
const norm = (s) => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');

/* ---------- Copertine: URL reale oppure segnaposto grafico a tema Marvel ---------- */
const PALETTES = [['#ed1d24','#5a0a0e'],['#1565c0','#0b2a52'],['#2e7d32','#0d3312'],['#f9a825','#6d4300'],['#6a1b9a','#2a0a40'],['#00838f','#023b40'],['#c2185b','#4a0726']];
const hash = (s) => [...s].reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7);
function wrap(text, n) { const out = []; let line = ''; for (const w of text.split(' ')) { if ((line + ' ' + w).trim().length > n) { out.push(line); line = w; } else line = (line + ' ' + w).trim(); } if (line) out.push(line); return out.slice(0, 4); }
function placeholder(c, variantIdx = 0, unavailable = false) {
  const [a, b] = PALETTES[(hash(c.series) + variantIdx) % PALETTES.length];
  const lines = wrap(c.series.toUpperCase(), 13).map((l, i) => `<text x="150" y="${150 + i * 34}" text-anchor="middle" font-size="28" font-weight="900" fill="#fff" font-family="Impact,Arial Black,sans-serif">${esc(l)}</text>`).join('');
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 450"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient><pattern id="p" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="1.6" fill="#fff" opacity=".12"/></pattern></defs><rect width="300" height="450" fill="url(#g)"/><rect width="300" height="450" fill="url(#p)"/><rect x="0" y="0" width="300" height="40" fill="#ed1d24"/><text x="14" y="28" font-size="22" font-weight="900" fill="#fff" font-family="Impact,Arial Black,sans-serif">MARVEL</text><text x="286" y="28" text-anchor="end" font-size="14" font-weight="700" fill="#fff" font-family="Arial">${esc(c.date.slice(0, 4))}</text>${lines}<text x="150" y="372" text-anchor="middle" font-size="64" font-weight="900" fill="#fff" font-family="Impact,Arial Black,sans-serif">#${esc(c.number)}</text>${variantIdx ? `<text x="150" y="402" text-anchor="middle" font-size="14" fill="#fff" font-family="Arial">${esc((c.variants[variantIdx - 1] || {}).label || 'Variant')}</text>` : ''}${unavailable ? '<text x="150" y="430" text-anchor="middle" font-size="11" fill="#fff" opacity=".8" font-family="Arial">copertina non disponibile</text>' : ''}</svg>`;
  return 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
}
function coverUrl(c, v = 0) { const real = v === 0 ? c.cover : (c.variants[v - 1] || {}).cover; return real || placeholder(c, v); }
function altText(c, v = 0) { const w = c.creators.coverArtist; return `Copertina di ${c.title}${v ? ' – ' + (c.variants[v - 1] || {}).label : ''}${w ? ' - Art di ' + w : ''}`; }
function img(c, v = 0, extra = '') {
  const real = (v === 0 ? c.cover : (c.variants[v - 1] || {}).cover);
  return `<img loading="lazy" decoding="async" src="${esc(coverUrl(c, v))}" alt="${esc(altText(c, v))}" ${real ? `data-fb="${esc(placeholder(c, v, true))}"` : ''} ${extra}>`;
}
document.addEventListener('error', e => { const t = e.target; if (t.tagName === 'IMG' && t.dataset.fb && t.src !== t.dataset.fb) t.src = t.dataset.fb; }, true);

/* ---------- Stato ---------- */
const KEY = 'marvel-catalog-v1';
let saved = {}; try { saved = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
const lib = saved.lib || {};                 // id -> {wish, reading, read, owned}
const state = { q: '', sort: 'new', mode: saved.mode || 'grid', view: 'catalog', libTab: 'all',
  f: { era: new Set(), character: new Set(), writer: new Set(), penciler: new Set(), coverArtist: new Set(), type: new Set(), series: new Set(), status: new Set() } };
const persist = () => { try { localStorage.setItem(KEY, JSON.stringify({ lib, mode: state.mode, theme: document.documentElement.dataset.theme })); } catch (e) {} };
const L = (id) => lib[id] || (lib[id] = {});
const LABELS = { wish: 'Da leggere', reading: 'In lettura', read: 'Letto', owned: 'Posseduto' };
const FILTERS = [
  ['era', 'Era editoriale', c => c.era ? [c.era] : []], ['character', 'Personaggi / Team', c => c.characters],
  ['writer', 'Sceneggiatore', c => c.creators.writer ? [c.creators.writer] : []], ['penciler', 'Disegnatore', c => c.creators.penciler ? [c.creators.penciler] : []],
  ['coverArtist', 'Copertinista', c => c.creators.coverArtist ? [c.creators.coverArtist] : []], ['type', 'Tipologia', c => [c.type]],
  ['series', 'Collana / Serie', c => [c.series]],
  ['status', 'La mia libreria', c => Object.keys(LABELS).filter(k => lib[c.id]?.[k])]];
const statusLabel = (k) => LABELS[k];

function toast(msg) { const t = el(`<div class="toast" role="status">${esc(msg)}</div>`); $('#toasts').append(t); setTimeout(() => { t.style.opacity = 0; t.style.transition = 'opacity .3s'; setTimeout(() => t.remove(), 300); }, 2600); }
function toggle(id, key) {
  const s = L(id); s[key] = !s[key];
  if (key === 'read' && s.read) s.reading = false;
  if (key === 'reading' && s.reading) s.read = false;
  persist(); toast(`${BY_ID[id].title}: ${s[key] ? 'aggiunto a' : 'tolto da'} “${LABELS[key]}”`); refresh();
}

/* ---------- Filtri ---------- */
function matches(c, skip) {
  if (state.q) { const q = norm(state.q); const hay = norm([c.title, c.series, c.synopsis, c.event || '', c.characters.join(' '), Object.values(c.creators).join(' ')].join(' ')); if (!q.split(/\s+/).every(w => hay.includes(w))) return false; }
  for (const [k, , get] of FILTERS) { if (k === skip) continue; const set = state.f[k]; if (set.size && !get(c).some(v => set.has(v))) return false; }
  return true;
}
function result() {
  const r = COMICS.filter(c => matches(c));
  const by = { new: (a, b) => b.date.localeCompare(a.date), old: (a, b) => a.date.localeCompare(b.date), az: (a, b) => a.title.localeCompare(b.title, 'it', { numeric: true }),
    read: (a, b) => (a.event && b.event ? (a.event === b.event ? a.readingOrder - b.readingOrder : a.event.localeCompare(b.event)) : a.event ? -1 : b.event ? 1 : a.date.localeCompare(b.date)) };
  return r.sort(by[state.sort]);
}
function renderFilters() {
  const open = new Set([...document.querySelectorAll('#filters details[open]')].map(d => d.dataset.k));
  if (!open.size && !renderFilters.done) ['era', 'character'].forEach(k => open.add(k));
  renderFilters.done = true;
  $('#filters').innerHTML = FILTERS.map(([k, label, get]) => {
    const counts = new Map();
    COMICS.filter(c => matches(c, k)).forEach(c => get(c).forEach(v => counts.set(v, (counts.get(v) || 0) + 1)));
    state.f[k].forEach(v => counts.has(v) || counts.set(v, 0));
    let keys = [...counts.keys()];
    keys = k === 'era' ? keys.sort((a, b) => DATA.eras.indexOf(a) - DATA.eras.indexOf(b)) : keys.sort((a, b) => a.localeCompare(b, 'it'));
    if (!keys.length && k !== 'status') return '';
    return `<details class="fg" data-k="${k}" ${open.has(k) || state.f[k].size ? 'open' : ''}><summary>${label}${state.f[k].size ? ` (${state.f[k].size})` : ''}</summary><div class="opts">${keys.map(v => `<label class="opt"><input type="checkbox" data-k="${k}" value="${esc(v)}" ${state.f[k].has(v) ? 'checked' : ''}> ${esc(k === 'status' ? statusLabel(v) || v : v)} <span class="n">${counts.get(v)}</span></label>`).join('') || '<span class="muted">Nessuna opzione</span>'}</div></details>`;
  }).join('');
}
function renderChips() {
  const chips = [];
  if (state.q) chips.push(['q', '', `Ricerca: “${state.q}”`]);
  for (const k in state.f) state.f[k].forEach(v => chips.push([k, v, k === 'status' ? LABELS[v] : v]));
  $('#chips').innerHTML = chips.map(([k, v, l]) => `<span class="chip">${esc(l)}<button data-k="${k}" data-v="${esc(v)}" aria-label="Rimuovi filtro ${esc(l)}">✕</button></span>`).join('');
}

/* ---------- Griglia con scorrimento infinito ---------- */
let shown = [], rendered = 0; const CHUNK = 24;
function cardHtml(c) {
  const s = lib[c.id] || {}; const st = s.read ? 'Letto' : s.reading ? 'In lettura' : s.wish ? 'Da leggere' : s.owned ? 'Posseduto' : '';
  const q = `<button class="qb ${s.wish ? 'on' : ''}" data-act="wish" data-id="${c.id}" aria-pressed="${!!s.wish}" aria-label="Aggiungi alla lista di lettura: ${esc(c.title)}" title="Aggiungi alla lista di lettura">＋</button>
<button class="qb ${s.read ? 'on' : ''}" data-act="read" data-id="${c.id}" aria-pressed="${!!s.read}" aria-label="Segna come letto: ${esc(c.title)}" title="Segna come letto">✓</button>
<button class="qb ${s.owned ? 'on' : ''}" data-act="owned" data-id="${c.id}" aria-pressed="${!!s.owned}" aria-label="Ce l'ho in collezione: ${esc(c.title)}" title="Ce l'ho in collezione">📚</button>
<button class="qb" data-act="open" data-id="${c.id}" aria-label="Anteprima rapida: ${esc(c.title)}" title="Anteprima rapida">👁</button>`;
  return `<article class="card" data-id="${c.id}"><div class="cover"><button class="open" data-act="open" data-id="${c.id}" aria-label="Apri la scheda di ${esc(c.title)}"></button>${img(c)}
${c.variants.length ? `<button class="badge" data-act="variants" data-id="${c.id}" aria-label="Sfoglia ${c.variants.length} variant di ${esc(c.title)}">+${c.variants.length} Variant</button>` : ''}
${st ? `<span class="status">${st}</span>` : ''}<div class="quick">${q}</div></div>
<div class="meta"><b>${esc(c.title)}</b><span>${esc(fmtDate(c.date))}</span>
<span class="hide-s l">${esc(c.creators.writer)}</span><span class="hide-s l">${esc(c.creators.penciler)}</span><span class="hide-s l">${esc(c.series)} #${esc(c.number)}</span><span class="lq">${q}</span></div></article>`;
}
function loadMore() {
  const g = $('#grid'); const next = shown.slice(rendered, rendered + CHUNK);
  g.insertAdjacentHTML('beforeend', next.map(cardHtml).join('')); rendered += next.length;
}
function renderCatalog() {
  shown = result(); rendered = 0;
  $('#grid').innerHTML = ''; $('#grid').classList.toggle('list', state.mode === 'list');
  $('#vGrid').classList.toggle('active', state.mode === 'grid'); $('#vGrid').setAttribute('aria-pressed', state.mode === 'grid');
  $('#vList').classList.toggle('active', state.mode === 'list'); $('#vList').setAttribute('aria-pressed', state.mode === 'list');
  $('#resultInfo').textContent = `${shown.length} albi su ${COMICS.length}`;
  if (!shown.length) $('#grid').innerHTML = '<div class="empty" style="grid-column:1/-1"><h2>Nessun albo trovato</h2><p>Prova a togliere qualche filtro.</p></div>';
  else { loadMore(); }
  renderChips();
}
const io = new IntersectionObserver(es => { if (es[0].isIntersecting && state.view === 'catalog' && rendered < shown.length) { loadMore(); } }, { rootMargin: '600px' });
io.observe($('#sentinel'));

/* ---------- Viste ---------- */
function setView(v) {
  state.view = v;
  ['catalog', 'guides', 'library'].forEach(n => $('#view-' + n).hidden = n !== v);
  document.querySelectorAll('.nav-btn').forEach(b => b.classList.toggle('active', b.dataset.view === v));
  $('#sidebar').style.display = v === 'catalog' ? '' : 'none';
  refresh(); window.scrollTo({ top: 0 });
}
function evProgress(name) { const list = COMICS.filter(c => c.event === name); const n = list.filter(c => lib[c.id]?.read).length; return [n, list.length]; }
function miniCard(c, extra = '') { return `<button class="mini" data-act="open" data-id="${c.id}">${img(c)}<b>${esc(c.title)}</b>${extra}</button>`; }
function renderGuides() {
  $('#view-guides').innerHTML = `<h1 class="vt">Guide di lettura</h1><p class="muted">Segui gli eventi albo per albo, nell'ordine giusto. Tocca un numero per aprirlo; il pallino rosso indica gli albi già letti.</p>` +
    DATA.guides.map(g => { const [n, t] = evProgress(g.event); return `<section class="gcard" aria-label="${esc(g.event)}"><header><div><h2>${esc(g.event)}</h2><span class="muted">${esc(g.tagline)}</span></div><div style="min-width:220px"><div>Hai letto <b>${n}/${t}</b> albi di ${esc(g.event)}</div><div class="progress" role="progressbar" aria-valuemin="0" aria-valuemax="${t}" aria-valuenow="${n}" aria-label="Avanzamento ${esc(g.event)}"><i style="width:${t ? n / t * 100 : 0}%"></i></div></div></header>
<div class="timeline">${g.comics.map(id => { const c = BY_ID[id]; return `<button class="tl ${lib[id]?.read ? 'done' : ''}" data-act="open" data-id="${id}">${img(c)}<b>${c.readingOrder}.</b><small>${esc(fmtDate(c.date))}</small></button>`; }).join('')}</div></section>`; }).join('');
}
function renderLibrary() {
  const tabs = [['all', 'Tutti'], ...Object.entries(LABELS)];
  const inLib = COMICS.filter(c => Object.values(lib[c.id] || {}).some(Boolean));
  const list = state.libTab === 'all' ? inLib : inLib.filter(c => lib[c.id][state.libTab]);
  const counts = Object.keys(LABELS).map(k => `<div class="stat"><b>${COMICS.filter(c => lib[c.id]?.[k]).length}</b>${LABELS[k]}</div>`).join('');
  const events = DATA.guides.map(g => [g.event, ...evProgress(g.event)]).filter(e => e[1] > 0);
  const series = [...new Set(COMICS.map(c => c.series))].map(s => { const l = COMICS.filter(c => c.series === s); return [s, l.filter(c => lib[c.id]?.read).length, l.length]; }).filter(x => x[1] > 0 && x[2] > 1 && !DATA.guides.some(g => g.event === x[0]));
  const owned = [...new Set(COMICS.filter(c => c.collection).map(c => c.series))].map(s => { const l = COMICS.filter(c => c.series === s); return [s, l.filter(c => lib[c.id]?.owned).length, l.length]; }).filter(x => x[1] > 0);
  $('#view-library').innerHTML = `<h1 class="vt">La mia libreria</h1><p class="muted">I tuoi albi restano salvati su questo dispositivo.</p><div class="stats">${counts}</div>
${events.length || series.length ? `<h3>Avanzamento</h3>` + [...events, ...series].map(([n, r, t]) => `<p style="margin:8px 0">Hai letto <b>${r}/${t}</b> albi di ${esc(n)}<span class="progress"><i style="width:${r / t * 100}%"></i></span></p>`).join('') : ''}
${owned.length ? `<h3>Collane in collezione</h3>` + owned.map(([n, r, t]) => `<p style="margin:8px 0">Hai <b>${r}/${t}</b> volumi di ${esc(n)}<span class="progress"><i style="width:${r / t * 100}%"></i></span></p>`).join('') : ''}
<div class="tabs" role="tablist">${tabs.map(([k, l]) => `<button role="tab" aria-selected="${state.libTab === k}" class="${state.libTab === k ? 'on' : ''}" data-tab="${k}">${l}</button>`).join('')}</div>
${list.length ? `<div class="grid">${list.map(cardHtml).join('')}</div>` : `<div class="empty"><h2>Qui non c'è ancora niente</h2><p>Passa sopra una copertina e usa i pulsanti ＋ e ✓ per aggiungere i tuoi albi.</p><button class="btn" data-view="catalog">Vai al catalogo</button></div>`}`;
}
function refresh() {
  const n = COMICS.filter(c => Object.values(lib[c.id] || {}).some(Boolean)).length; $('#libCount').textContent = n;
  renderFilters();
  if (state.view === 'catalog') renderCatalog(); else if (state.view === 'guides') renderGuides(); else renderLibrary();
  if (!$('#panel').hidden && current) renderPanel(current.id, current.v, true);
}

/* ---------- Scheda dettaglio ---------- */
let current = null, lastFocus = null;
function renderPanel(id, v = 0, keep = false) {
  const c = BY_ID[id]; current = { id, v }; const p = $('#panel'); const s = lib[id] || {};
  const filterTag = (k, val) => `<button class="tag" data-filter="${k}" data-v="${esc(val)}" title="Filtra per ${esc(val)}">${esc(val)}</button>`;
  const same = COMICS.filter(x => x.event && x.event === c.event).sort((a, b) => a.readingOrder - b.readingOrder);
  let next = '';
  if (c.event) { const i = same.findIndex(x => x.id === id); const prev = same[i - 1], nx = same[i + 1]; const [r, t] = evProgress(c.event);
    next = `<h3>Ordine di lettura – ${esc(c.event)}</h3><p>Hai letto ${r}/${t} albi di ${esc(c.event)}</p><div class="progress"><i style="width:${r / t * 100}%"></i></div><div class="minis" style="margin-top:10px">${prev ? miniCard(prev, '<small class="muted">← Prima</small>') : ''}${nx ? miniCard(nx, '<small class="muted">Continua con →</small>') : ''}</div>`; }
  const rel = c.related.map(i => BY_ID[i]);
  p.innerHTML = `<div class="panel-top"><span class="muted">${esc(c.series)} #${esc(c.number)}</span><button class="icon-btn" id="closePanel" aria-label="Chiudi la scheda">✕</button></div>
<div class="pcols"><div><button class="pcover" data-zoom aria-label="Ingrandisci la copertina">${img(c, v)}</button>
${c.variants.length ? `<div class="thumbs" role="group" aria-label="Variant cover"><button data-v="0" class="${v === 0 ? 'on' : ''}" aria-label="Copertina principale">${img(c, 0)}</button>${c.variants.map((x, i) => `<button data-v="${i + 1}" class="${v === i + 1 ? 'on' : ''}" aria-label="${esc(x.label)}">${img(c, i + 1)}</button>`).join('')}</div>` : ''}</div>
<div><h2 id="panelTitle">${esc(c.title)}</h2><div class="muted">${esc(fmtDate(c.date))} · ${esc(c.type)}${c.era ? ' · ' + filterTag('era', c.era) : ''}</div><div style="margin-top:6px">${filterTag('series', c.series)}</div>
${c.synopsis ? `<h3>Sinossi (senza spoiler)</h3><p>${esc(c.synopsis)}</p>` : ''}</div></div>
<div class="states" role="group" aria-label="La mia libreria">${Object.entries(LABELS).map(([k, l]) => `<button class="st ${s[k] ? 'on' : ''}" data-act="${k}" aria-pressed="${!!s[k]}">${l}</button>`).join('')}</div>
${c.creators.writer ? `<h3>Team creativo</h3><dl class="creators"><dt>Sceneggiatore</dt><dd>${filterTag('writer', c.creators.writer)}</dd><dt>Disegnatore</dt><dd>${filterTag('penciler', c.creators.penciler)}</dd><dt>Copertinista</dt><dd>${filterTag('coverArtist', c.creators.coverArtist)}</dd></dl>` : ''}
${c.characters.length ? `<h3>Personaggi presenti</h3><div>${c.characters.map(x => filterTag('character', x)).join('')}</div>` : ''}${next}
${rel.length ? `<h3>Leggi anche</h3><div class="minis">${rel.map(x => miniCard(x)).join('')}</div>` : ''}`;
  if (!keep) { p.hidden = false; $('#closePanel').focus(); }
}
function openPanel(id, v = 0) { lastFocus = document.activeElement; renderPanel(id, v); }
function closePanel() { $('#panel').hidden = true; current = null; $('#lightbox').hidden = true; lastFocus && lastFocus.focus && lastFocus.focus(); }

/* ---------- Ricerca con autocompletamento ---------- */
let sug = [], sugIdx = -1;
function suggest() {
  const q = norm($('#search').value.trim()); const box = $('#suggest');
  if (!q) { box.hidden = true; $('#search').setAttribute('aria-expanded', 'false'); return; }
  const uniq = (arr) => [...new Set(arr)].filter(x => norm(x).includes(q)).slice(0, 4);
  sug = [...COMICS.filter(c => norm(c.title).includes(q)).slice(0, 5).map(c => ({ t: 'Albo', label: c.title, id: c.id })),
    ...uniq(COMICS.flatMap(c => c.characters)).map(x => ({ t: 'Personaggio', label: x, k: 'character' })),
    ...uniq(COMICS.flatMap(c => Object.values(c.creators).filter(Boolean))).map(x => ({ t: 'Autore', label: x, k: 'author' }))];
  sugIdx = -1; box.innerHTML = sug.map((s, i) => `<li role="option" id="sg${i}" data-i="${i}">${esc(s.label)}<small>${s.t}</small></li>`).join('') || '<li class="muted">Nessun suggerimento</li>';
  box.hidden = false; $('#search').setAttribute('aria-expanded', 'true');
}
function pick(i) {
  const s = sug[i]; if (!s) return; $('#suggest').hidden = true;
  if (s.id) { openPanel(s.id); return; }
  $('#search').value = ''; state.q = '';
  if (s.k === 'author') { for (const k of ['writer', 'penciler', 'coverArtist']) if (COMICS.some(c => c.creators[k] === s.label)) state.f[k].add(s.label); }
  else state.f.character.add(s.label);
  if (state.view !== 'catalog') setView('catalog'); else refresh();
}

/* ---------- Eventi ---------- */
document.addEventListener('click', e => {
  const t = e.target.closest('[data-act],[data-filter],[data-view],[data-tab],[data-k][data-v],.thumbs button,[data-zoom]'); 
  if (!e.target.closest('.search')) $('#suggest').hidden = true;
  if (!t) return;
  if (t.dataset.view) { e.preventDefault(); setView(t.dataset.view); return; }
  if (t.dataset.tab) { state.libTab = t.dataset.tab; renderLibrary(); return; }
  if (t.dataset.filter) { state.f[t.dataset.filter].add(t.dataset.v); closePanel(); if (state.view !== 'catalog') setView('catalog'); else refresh(); toast(`Filtro: ${t.dataset.v}`); return; }
  if (t.dataset.zoom !== undefined) { const lb = $('#lightbox'); const im = $('img', t); lb.querySelector('img').src = im.src; lb.querySelector('img').alt = im.alt; lb.hidden = false; lb.querySelector('button').focus(); return; }
  if (t.closest('.thumbs')) { renderPanel(current.id, +t.dataset.v, true); return; }
  if (t.closest('.chip')) { const k = t.dataset.k; if (k === 'q') { state.q = ''; $('#search').value = ''; } else state.f[k].delete(t.dataset.v); refresh(); return; }
  const act = t.dataset.act, id = t.dataset.id || current?.id;
  if (act === 'open') openPanel(id);
  else if (act === 'variants') { openPanel(id, 1); }
  else if (LABELS[act]) toggle(id, act);
});
document.addEventListener('change', e => { const i = e.target; if (i.matches('#filters input')) { const s = state.f[i.dataset.k]; i.checked ? s.add(i.value) : s.delete(i.value); refresh(); } });
$('#resetFilters').onclick = () => { for (const k in state.f) state.f[k].clear(); state.q = ''; $('#search').value = ''; refresh(); toast('Filtri azzerati'); };
$('#sort').onchange = (e) => { state.sort = e.target.value; refresh(); };
$('#vGrid').onclick = () => { state.mode = 'grid'; persist(); renderCatalog(); };
$('#vList').onclick = () => { state.mode = 'list'; persist(); renderCatalog(); };
$('#closePanel') ; document.addEventListener('click', e => { if (e.target.id === 'closePanel') closePanel(); if (e.target.closest('#lightbox')) $('#lightbox').hidden = true; });
$('#toggleSidebar').onclick = () => $('#sidebar').classList.toggle('collapsed');
const drawer = (on) => { $('#sidebar').classList.toggle('open', on); $('#scrim').classList.toggle('on', on); };
$('#openFilters').onclick = () => drawer(true); $('#closeFilters').onclick = () => drawer(false); $('#scrim').onclick = () => drawer(false);
let timer; $('#search').addEventListener('input', e => { suggest(); clearTimeout(timer); timer = setTimeout(() => { state.q = e.target.value.trim(); if (state.view !== 'catalog') setView('catalog'); else refresh(); }, 150); });
$('#search').addEventListener('keydown', e => {
  const box = $('#suggest'); const items = box.querySelectorAll('[role=option]');
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); if (!items.length) return; sugIdx = (sugIdx + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length; items.forEach((x, i) => x.setAttribute('aria-selected', i === sugIdx)); $('#search').setAttribute('aria-activedescendant', 'sg' + sugIdx); }
  else if (e.key === 'Enter' && sugIdx >= 0) { e.preventDefault(); pick(sugIdx); }
  else if (e.key === 'Escape') box.hidden = true;
});
$('#suggest').addEventListener('mousedown', e => { const li = e.target.closest('li[data-i]'); if (li) { e.preventDefault(); pick(+li.dataset.i); } });
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') { if (!$('#lightbox').hidden) $('#lightbox').hidden = true; else if (!$('#panel').hidden) closePanel(); else drawer(false); }
  if (e.key === '/' && !/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); $('#search').focus(); }
  if (e.key === 'Tab' && !$('#panel').hidden) { const f = [...$('#panel').querySelectorAll('button')].filter(b => b.offsetParent); if (!f.length) return; const first = f[0], last = f[f.length - 1]; if (!$('#panel').contains(document.activeElement)) { e.preventDefault(); first.focus(); } else if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); } else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); } }
});
/* tema */
function applyTheme(t) { document.documentElement.dataset.theme = t; $('#themeToggle').textContent = t === 'dark' ? '☾' : '☀'; $('#themeToggle').setAttribute('aria-label', t === 'dark' ? 'Passa al tema chiaro' : 'Passa al tema scuro'); }
applyTheme(saved.theme || 'dark');
$('#themeToggle').onclick = () => { applyTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'); persist(); };
if (matchMedia('(max-width:900px)').matches) $('#sidebar').classList.remove('collapsed');
refresh();
})();
