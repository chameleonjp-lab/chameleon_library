'use strict';

const one = (selector, parent = document) => parent.querySelector(selector);
const all = (selector, parent = document) => [...parent.querySelectorAll(selector)];
const byId = id => document.getElementById(id);
const resumeKey = 'chameleon-library.reading.v1';

const entryKey = () => 'chameleon-library.page.' + location.pathname + location.search + location.hash;
const navigation = performance.getEntriesByType('navigation')[0];
const returning = navigation && ['back_forward','reload'].includes(navigation.type);
let savedEntry = returning ? history.state : null;
if (returning && !savedEntry) {
  // WebKit can discard replaceState data when it reconstructs a history entry.
  try { savedEntry = JSON.parse(sessionStorage.getItem(entryKey())); } catch { /* Optional restoration. */ }
}
let entry = { ...savedEntry };
function remember(values, url) {
  entry = { ...entry, ...values };
  try { history.replaceState(entry, '', url); } catch { /* Reading also works without history storage. */ }
}
function chapterHash() {
  const id = location.hash.slice(1);
  if (!id) return;
  let target = byId(id);
  if (target) {
    for (let p = target.parentElement; p; p = p.parentElement) {
      if (p.tagName === 'DETAILS') p.open = true;
    }
    if (target.matches('.part, .part-body details, .sources')) target.open = true;
    // Native navigation runs before closed ancestor details have opened.
    if (target.closest('.part')) target.scrollIntoView();
    return;
  }
  const chapter = one('[data-chapter]');
  if (!chapter || !id.startsWith('para-')) return;
  const moved = JSON.parse(chapter.dataset.moves)[id];
  target = byId(moved || 'chapter-top');
  remember({}, '#' + target.id);
  byId('link-status').textContent = moved ? '改訂後の段落を開きました。' : 'この段落は見つかりません。章頭からお読みください。';
  target.scrollIntoView();
}

if (savedEntry?.opened) {
  for (const id of savedEntry.opened) {
    const panel = byId(id);
    if (panel instanceof HTMLDetailsElement) panel.open = true;
  }
}
chapterHash();
addEventListener('hashchange', chapterHash);

function snapshot() {
  remember({
    opened: all('details[open][id]').map(d => d.id),
    top: scrollY,
    focus: document.activeElement?.id || entry.focus || null
  });
  try { sessionStorage.setItem(entryKey(), JSON.stringify(entry)); } catch { /* Private or full storage. */ }
}
addEventListener('pagehide', snapshot);
document.addEventListener('click', event => {
  const a = event.target.closest('a[href]');
  if (!a) return;
  if (!a.id) {
    const row = a.closest('[id^="find-"], article, details[id]');
    if (row) a.id = 'return-' + row.id + '-' + all('a', row).indexOf(a);
  }
  snapshot();
  if (a.id) remember({ focus: a.id });
});

function coverPhoto() {
  const frame = byId('frame');
  if (!frame) return;
  const buttons = all('[data-view]');
  const retry = byId('retry');
  const status = byId('photo-status');
  let current = 'eye';
  let requested = 'eye';
  let request = 0;
  const views = {
    eye: [800, 637, '小さな黒い瞳を囲む、円すい状のまぶたと細かな鱗。'],
    face: [1180, 847, '正面から見た顔全体。口の両側に二つの眼が張り出している。']
  };

  function failed(view) {
    status.textContent = current === view ? '写真を読み込めませんでした。' : '選んだ写真を読み込めませんでした。';
    retry.hidden = false;
  }
  const initial = one('img', frame);
  initial.addEventListener('error', () => { if (!request) failed('eye'); });
  if (initial.complete && !initial.naturalWidth) failed('eye');

  async function select(view, force = false) {
    const token = ++request;
    requested = view;
    retry.hidden = true;
    status.textContent = '';
    if (view === current && !force && one('img:last-child', frame).naturalWidth) return;
    const [width, height, alt] = views[view];
    const next = new Image(width, height);
    next.alt = alt;
    next.sizes = initial.sizes;
    try {
      await new Promise((resolve, reject) => {
        next.onload = resolve;
        next.onerror = reject;
        next.srcset = 'assets/' + view + '-480.webp 480w, assets/' + view + '-' + width + '.webp ' + width + 'w';
        next.src = 'assets/' + view + '-' + width + '.webp';
      });
      if (typeof next.decode === 'function') await next.decode();
    } catch {
      if (token === request) failed(view);
      return;
    }
    if (token !== request) return;
    const previous = all('img', frame);
    current = view;
    remember({ view });
    for (const button of buttons) button.setAttribute('aria-pressed', String(button.dataset.view === view));
    previous.forEach(img => img.alt = '');
    const finish = () => previous.forEach(img => img.remove());
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      next.classList.add('arriving');
      next.addEventListener('animationend', finish, { once: true });
      setTimeout(finish, 230);
    } else {
      finish();
    }
    frame.append(next);
  }
  one('.angles').hidden = false;
  for (const button of buttons) button.addEventListener('click', () => select(button.dataset.view));
  retry.addEventListener('click', () => select(requested, true));
  if (savedEntry?.view === 'face') select('face');
}

function search() {
  const form = byId('filters');
  if (!form) return;
  const query = byId('query'), part = byId('part');
  const groups = all('[data-part]');
  const rows = groups.map(group => all('[data-search]', group));
  const normalize = text => text.normalize('NFKC').toLocaleLowerCase('ja').replaceAll('眼','目');
  const params = new URL(location.href).searchParams;
  query.value = params.get('q') || '';
  part.value = groups.some(g => g.dataset.part === params.get('part')) ? params.get('part') : '';
  form.hidden = false;
  let composing = false;
  function update() {
    const words = normalize(query.value).trim().split(/\s+/).filter(Boolean);
    let total = 0;
    groups.forEach((group, i) => {
      let matches = 0;
      for (const row of rows[i]) {
        row.hidden = (part.value && part.value !== group.dataset.part) || !words.every(word => normalize(row.dataset.search).includes(word));
        if (!row.hidden) matches++;
      }
      group.hidden = matches === 0;
      total += matches;
    });
    byId('count').textContent = total + '件の問い';
    byId('empty').hidden = total !== 0;
    if (!total) one('p',byId('empty')).textContent = '「' + query.value + '」に一致する問いがありません。';
    byId('picks').hidden = Boolean(words.length || part.value);
    const url = new URL(location.href);
    for (const [key,value] of [['q',query.value],['part',part.value]]) {
      if (value) url.searchParams.set(key,value);
      else url.searchParams.delete(key);
    }
    remember({}, url);
  }
  query.addEventListener('compositionstart', () => composing = true);
  query.addEventListener('compositionend', () => { composing = false; update(); });
  query.addEventListener('input', e => { if (!composing && !e.isComposing) update(); });
  part.addEventListener('change', update);
  form.addEventListener('submit', e => { e.preventDefault(); if (!composing) update(); });
  byId('clear').addEventListener('click', () => { query.value = part.value = ''; update(); query.focus(); });
  update();
}

function showResume() {
  const box = byId('resume');
  if (!box) return;
  box.hidden = true;
  let saved;
  try { saved = JSON.parse(localStorage.getItem(resumeKey)); } catch { return; }
  if (!saved || !/^ch(0[1-9]|[12]\d|30)$/.test(saved.chapter) || !/^para-[a-z0-9-]+$/.test(saved.id)
      || typeof saved.title !== 'string' || typeof saved.section !== 'string') return;
  const a = document.createElement('a'), remove = document.createElement('button');
  a.href = 'chapters/' + saved.chapter + '/#' + saved.id;
  a.textContent = '前回の続き　' + saved.title + ' ／ ' + saved.section;
  remove.textContent = '記録を消す';
  remove.onclick = () => {
    try { localStorage.removeItem(resumeKey); } catch { return; }
    box.hidden = true;
    one('.brand').focus();
  };
  box.replaceChildren(a,remove);
  box.hidden = false;
}

function readChapter() {
  const chapter = one('[data-chapter]');
  if (!chapter) return;
  for (const button of all('.close-note')) {
    button.hidden = false;
    button.onclick = () => {
      const details = button.closest('details');
      details.open = false;
      one('summary',details).focus();
    };
  }
  let timer, current, lastSaved;
  const passages = all('.passage');
  function measure() {
    const center = innerHeight / 2;
    const hit = passages.find(p => {
      const r = p.getBoundingClientRect();
      return r.top <= center && r.bottom >= center;
    });
    if (hit === current) return;
    current = hit;
    clearTimeout(timer);
    if (!hit || document.hidden || hit.id === lastSaved) return;
    timer = setTimeout(() => {
      if (document.hidden || current !== hit) return;
      try {
        localStorage.setItem(resumeKey, JSON.stringify({ chapter: chapter.dataset.chapter, title: chapter.dataset.title,
          section: hit.dataset.section, id: hit.id }));
        lastSaved = hit.id;
      } catch { /* Keep normal reading available. */ }
    }, 1000);
  }
  let pending = false;
  function queue() {
    if (pending) return;
    pending = true;
    requestAnimationFrame(() => { pending = false; measure(); });
  }
  for (const type of ['scroll','resize','pageshow']) addEventListener(type,queue,{passive:true});
  document.addEventListener('toggle',queue,true);
  document.addEventListener('visibilitychange', () => { clearTimeout(timer); current = null; queue(); });
  queue();
  chapter.addEventListener('click', async e => {
    const a = e.target.closest('.share');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    if (!navigator.share && !navigator.clipboard) return;
    e.preventDefault();
    try {
      if (navigator.share) await navigator.share({title: document.title, url: a.href});
      else {
        await navigator.clipboard.writeText(a.href);
        a.textContent = 'リンクをコピーしました';
        setTimeout(() => a.textContent = '段落を共有',2000);
      }
    } catch (error) { if (error.name !== 'AbortError') location.hash = a.hash; }
  });
  const woodcut = byId('woodcut');
  if (woodcut) {
    const plate = one('.plate',woodcut), options = one('.plate-options',woodcut);
    const loadPlate = () => {
      if (!woodcut.open || plate.firstChild) return;
      const img = new Image();
      img.alt = '木版の下に詩が組まれた1566年の刊本。動物の尾が輪を描いている。';
      img.onload = () => options.hidden = false;
      img.onerror = () => { img.remove(); options.hidden = true; };
      img.src = plate.dataset.url;
      plate.append(img);
    };
    woodcut.addEventListener('toggle',loadPlate);
    loadPlate();
    options.onclick = e => {
      const choice = e.target.closest('[data-plate]');
      if (!choice) return;
      plate.classList.toggle('detail',choice.dataset.plate === 'detail');
      for (const b of all('button',options)) b.setAttribute('aria-pressed',String(b === choice));
    };
  }
}

coverPhoto();
search();
showResume();
readChapter();
addEventListener('pageshow', e => {
  showResume();
  if (e.persisted || !savedEntry) return;
  requestAnimationFrame(() => {
    const key = savedEntry.focus || '';
    let focus = byId(key);
    if (!focus && key.startsWith('return-')) {
      const match = /^return-(.*)-(\d+)$/.exec(key);
      const row = match && byId(match[1]);
      if (row) focus = all('a',row)[Number(match[2])];
    }
    focus?.focus({preventScroll:true});
    if (Number.isFinite(savedEntry.top)) scrollTo(0,savedEntry.top);
  });
});
