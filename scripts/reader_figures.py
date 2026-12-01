"""Licensed illustrations for the web reader, keyed to stable manuscript passages."""
from html import escape
import json

LICENSES = {
    'CC BY 2.0': 'https://creativecommons.org/licenses/by/2.0/',
    'CC BY 4.0': 'https://creativecommons.org/licenses/by/4.0/',
    'CC BY-SA 3.0': 'https://creativecommons.org/licenses/by-sa/3.0/',
    'CC BY-SA 4.0': 'https://creativecommons.org/licenses/by-sa/4.0/',
    'Public domain': 'https://creativecommons.org/publicdomain/mark/1.0/',
}


def load_figures(web, chapters):
    passages = {p['paragraph_id'].lower(): cid.lower()
                for cid, ch in chapters.items() for p in ch['paragraphs'].values()}
    placements, entries = {}, []
    for figure in json.loads((web/'figures.json').read_text()):
        for key in ('title', 'creator', 'alt', 'caption', 'source'):
            if not figure[key].strip():
                raise ValueError(f'Missing {key} on {figure["image"]}')
        if (figure.get('kind') != 'diagram' and figure.get('license') not in LICENSES) or not figure['targets']:
            raise ValueError(f'Missing license or placement on {figure["image"]}')
        for pid in figure['targets']:
            if pid not in passages or pid in placements:
                raise ValueError(f'Unknown or duplicate figure placement: {pid}')
            placements[pid] = figure
        if 'entry' in figure:
            pid = figure['targets'][0]
            entries.append((passages[pid], pid, figure))
    return placements, entries


def credit(figure):
    source = escape(figure['source'])
    if figure.get('kind') == 'diagram':
        return f'作図　{escape(figure["creator"])} · <a href="{source}">この段落の出典</a>'
    label = figure['license']
    terms = 'パブリックドメイン' if label == 'Public domain' else label
    return (f'<span>{escape(figure["creator"])}</span> · '
            f'<a href="{source}" title="{escape(figure["title"])}">画像の出典</a> · '
            f'<a href="{LICENSES[label]}" rel="license">{terms}</a>')


def illustration(figure, pid):
    if figure.get('kind') == 'diagram':
        return (f'<figure class="book-figure diagram" id="fig-{pid}"><img src="../../assets/{escape(figure["image"])}" '
                f'width="{figure["width"]}" height="{figure["height"]}" loading="lazy" decoding="async" alt="{escape(figure["alt"])}">'
                f'<figcaption><strong>{escape(figure["title"])}</strong><p>{escape(figure["caption"])}</p><div class="image-credit">{credit(figure)}</div></figcaption></figure>')
    change = figure.get('edit', '掲載用に大きさを整え、WebPに変換。')
    return f'''<figure class="book-figure" id="fig-{pid}">
<div class="illustration-frame"><img src="../../assets/{escape(figure['image'])}"
 width="{figure['width']}" height="{figure['height']}" loading="lazy" decoding="async"
 alt="{escape(figure['alt'])}"></div>
<figcaption><p>{escape(figure['caption'])}</p><div class="image-credit">{credit(figure)}</div>
<details class="image-info"><summary>作品名・掲載時の変更</summary>
<p>{escape(figure['title'])}<br>{escape(change)}</p></details></figcaption></figure>'''


def illustrated_entries(entries):
    items = []
    for cid, pid, figure in entries:
        url = f'chapters/{cid}/#fig-{pid}'
        items.append(f'''<li><a class="entry-link" href="{url}">
<img src="assets/{escape(figure['thumbnail'])}" alt="" width="{figure['width']}" height="{figure['height']}"
 loading="lazy" decoding="async"><span><small>第{int(cid[2:])}章</small>{escape(figure['entry'])}</span></a>
<div class="image-credit">{credit(figure)}</div></li>''')
    return ('<section class="illustrated-entries"><h2>写真と図から読む</h2>'
            '<ul>' + ''.join(items) + '</ul></section>')
