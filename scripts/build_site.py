"""Generate a static, relocatable edition of カメレオンを知るレオン."""
import argparse
from html import escape as e
import json
from pathlib import Path
import re
import shutil
import subprocess
from xml.etree import ElementTree as ET

from reader_figures import illustrated_entries, illustration, load_figures
from web_book import ROOT, WEB, load_book

NAME = 'カメレオンを知るレオン'
PUBLIC_URL = 'https://chameleonjp-lab.github.io/chameleon_library/'
PHOTO = 'https://commons.wikimedia.org/wiki/File:Chameleon_in_close-up.jpg'
LICENSE = 'https://creativecommons.org/licenses/by-sa/4.0/'
ROMAN = ['Ⅰ','Ⅱ','Ⅲ','Ⅳ','Ⅴ','Ⅵ']


def link(url, label, attrs=''):
    return f'<a href="{e(url)}" {attrs}>{e(label)}</a>'


def chapter_url(cid, pid=None):
    return 'chapters/' + cid.lower() + '/' + ('#para-' + pid.lower() if pid else '')


def question_url(q):
    return chapter_url(q['cid'], next(iter(q['targets']), None))


def question_item(q, root):
    missing = '' if q['targets'] else '<small>対応する段落を確認中・章頭へ</small>'
    scope = f'<small class="scope">{e(q["status"])}　{e(q["scope"])}</small>' if q['scope'] else ''
    return (f'<a class="question" href="{e(root+question_url(q))}"><strong>{e(q["label"])}</strong>'
            f'<span>{e(q["text"])}</span>{missing}</a>'
            + (scope or f'<small class="scope">{e(q["status"])}</small>'))


def contents(parts, chapters, root):
    parts_html = []
    for i, (_, name) in enumerate(parts, 1):
        items = []
        for cid, ch in chapters.items():
            if ch['part'] != i:
                continue
            num = int(cid[2:])
            qs = ''.join(f'<li>{question_item(q,root)}</li>' for q in ch['questions'])
            items.append(f'<details id="toc-{cid.lower()}"><summary><small>第{num}章</small> {e(ch["title"])}</summary>'
                         f'{link(root+chapter_url(cid),"章頭から読む","class=chapter-link")}<ol>{qs}</ol></details>')
        parts_html.append(f'<details class="part" id="part-{i}"><summary><span class="roman">{ROMAN[i-1]}</span>'
                          f'<span><small>第{(i-1)*5+1}–{i*5}章</small>{e(name)}</span></summary>'
                          f'<div class="part-body">{"".join(items)}</div></details>')
    return ''.join(parts_html)


def shell(out, route, title, content, description, kind, chapter_number=None):
    root = '../' * len(Path(route).parts) or './'
    tab = NAME if not route else title + '｜' + NAME
    canonical = PUBLIC_URL + (route.strip('/') + '/' if route else '')
    entity = {'@context': 'https://schema.org', '@type': kind, 'name': title,
              'url': canonical, 'inLanguage': 'ja', 'description': description}
    if kind == 'Book':
        entity['@id'] = PUBLIC_URL + '#book'
    elif kind == 'Chapter':
        entity.update(position=chapter_number, isPartOf={'@type': 'Book', '@id': PUBLIC_URL + '#book', 'name': NAME})
    structured = json.dumps(entity, ensure_ascii=False).replace('<', r'\u003c')
    def nav(path, label):
        return link(root+path, label, 'aria-current="page"' if path == route+'/' else '')
    header = f'''<a class="skip" href="#main">本文へ</a>
<header><div class="wrap mast">{link(root,'カメレオンライブラリー','class=brand')}
<nav aria-label="サイト内の案内">{nav('contents/','目次')}{nav('questions/','問いを探す')}</nav></div></header>'''
    html = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(tab)}</title><meta name="theme-color" content="#f6f3e8">
<meta name="description" content="{e(description)}"><link rel="canonical" href="{e(canonical)}">
<meta property="og:locale" content="ja_JP"><meta property="og:site_name" content="{NAME}">
<meta property="og:type" content="{'article' if kind == 'Chapter' else 'website'}">
<meta property="og:title" content="{e(tab)}"><meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{e(canonical)}"><meta property="og:image" content="{PUBLIC_URL}assets/face-1180.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="sitemap" type="application/xml" href="{root}sitemap.xml">
<script type="application/ld+json">{structured}</script>
<link rel="stylesheet" href="{root}assets/reader.css"><script defer src="{root}assets/reader.js"></script></head>
<body data-root="{root}">{header}<main id="main" tabindex="-1">{content}</main>
<footer><div class="wrap"><span>{NAME}</span>{link(root,'表紙へ戻る')}</div></footer></body></html>'''
    target = out/route/'index.html'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html)
    return canonical


def cover(parts, chapters, entries):
    q = chapters['CH09']['questions'][0]
    return f'''<div class="wrap"><aside id="resume" hidden></aside>
<section class="cover"><h1><span>カメレオンを</span><span>知るレオン</span></h1>
<figure class="specimen"><div class="frame" id="frame">
<img id="specimen" width="800" height="637" fetchpriority="high" src="assets/eye-800.webp"
srcset="assets/eye-480.webp 480w, assets/eye-800.webp 800w" sizes="(max-width:767px) 95vw, 58vw"
alt="小さな黒い瞳を囲む、円すい状のまぶたと細かな鱗。"></div>
<figcaption><i lang="la">Chamaeleo chamaeleon</i><span>撮影 Mkrc85</span></figcaption>
<div class="angles" role="group" aria-label="写真の画角" hidden>
<button type="button" data-view="eye" aria-pressed="true">眼の接写</button>
<button type="button" data-view="face" aria-pressed="false">顔全体</button></div>
<noscript>{link('assets/face-1180.webp','顔全体の写真を開く')}</noscript>
<p id="photo-status" role="status"></p><button id="retry" hidden>写真を再読み込み</button></figure>
<div class="invitation"><p class="eyebrow">第9章　眼と感覚がとらえる世界</p>
<h2><span>この眼には、</span><span>どこまで見えている？</span></h2>
<p class="observation">眼の向きは写真で観察できます。<br>見えている範囲は、どう調べるのでしょう。</p>
{link(question_url(q),'第9章で読む　→','class=primary')}</div></section>
<details class="credit"><summary>写真の出典と利用条件</summary><p>“Chameleon in close-up” © Mkrc85。
同じ個体の眼と顔を切り抜き、縮小・形式変換しました。加工写真にも同じ利用条件を適用します。
{link(PHOTO,'元の写真')} ／ {link(LICENSE,'CC BY-SA 4.0')}</p></details>
{illustrated_entries(entries)}
<section class="contents"><div class="section-title"><h2>全6部の目次</h2><span>30章・150問</span></div>
{contents(parts,chapters,'')}</section></div>'''


def search_page(parts, chapters):
    groups, selects = [], ['<option value="">全ての部</option>']
    for i, (_, name) in enumerate(parts,1):
        selects.append(f'<option value="{i}">第{ROMAN[i-1]}部　{e(name)}</option>')
        rows = []
        for ch in chapters.values():
            if ch['part'] != i:
                continue
            for q in ch['questions']:
                fields = ' '.join([q['id'],q['label'],q['text'],ch['title'],q['aliases']])
                rows.append(f'<li id="find-{q["id"]}" data-search="{e(fields)}">'
                            f'<small>第{int(ch["id"][2:])}章　{e(ch["title"])}</small>{question_item(q,"../")}</li>')
        groups.append(f'<section class="results" data-part="{i}"><h2>第{ROMAN[i-1]}部　{e(name)}</h2><ol>{"".join(rows)}</ol></section>')
    picks = [chapters[c]['questions'][0] for c in ('CH09','CH07','CH20')]
    return f'''<div class="wrap narrow"><h1>問いを探す</h1>
<form id="filters" hidden><label>キーワード<input id="query" type="search" name="q" placeholder="例　目、色、舌" autocomplete="off"></label>
<label>部で絞る<select id="part" name="part">{"".join(selects)}</select></label></form>
<p id="count" role="status" aria-live="polite">150件の問い</p>
<aside id="picks"><h2>ここから読めます</h2>{''.join(link('../'+question_url(q),q['label']) for q in picks)}</aside>
<div id="empty" hidden><p></p><button id="clear">条件を消す</button> {link('../contents/','目次を開く')}</div>
{''.join(groups)}</div>'''


def table(block):
    rows = [line.strip('|').split('|') for line in block.splitlines()]
    def cells(row, tag):
        return '<tr>' + ''.join(f'<{tag}>{e(cell.strip())}</{tag}>' for cell in row) + '</tr>'
    return ('<div class="table-scroll" tabindex="0" role="region" aria-label="採用する30種の表"><table><thead>'
            +cells(rows[0],'th')+'</thead><tbody>'+''.join(cells(r,'td') for r in rows[2:])+'</tbody></table></div>')


def paragraph(p):
    anchor = p['anchor']
    sources = []
    for s in p['sources']:
        urls = s['urls']
        original = link(urls[0],'原資料を開く ↗') if urls else '原資料の公開URLは記録にありません。'
        detail = ' '.join(s['details'])
        sources.append(f'<li data-source="{e(s["id"])}"><b>{e(s["title"])}</b><p>{e(s["authors"])}（{e(str(s["year"]))}）</p>'
                       f'<p><strong>確認した範囲</strong>　{e(s["scope"])}</p>'
                       f'{original}　{link(s["record"],"資料記録 "+s["id"])}'
                       + (f'<details class="scope-more"><summary>取得箇所と留保</summary><p>{e(detail)}</p></details>' if detail else '')
                       + '</li>')
    claims = '、'.join(link(url,label) for label,url in p['claims'])
    return f'''<article class="passage" id="{anchor}" data-section="{e(p["section"])}" tabindex="-1"><p>{e(p["text"])}</p>
<div class="tools"><details id="sources-{anchor}" class="sources"><summary>この段落の出典　{len(sources)}件</summary>
<ol>{"".join(sources)}</ol><small>主張の記録　{claims}</small><button class="close-note" hidden>出典を閉じる</button></details>
{link('#'+anchor,'段落を共有', 'class="share" aria-label="この段落を共有"')}</div></article>'''


def historical_figure():
    original = 'https://archive.org/details/ARes29310/page/n62/mode/1up'
    image = 'https://archive.org/download/ARes29310/page/n62.jpg'
    return f'''<figure class="historical"><figcaption>アルチャート『エンブレマータ』1566年リヨン版・61頁</figcaption>
<p>巻いた尾と開いた口を、見出しや詩と一緒に見比べられます。セビリア大学図書館所蔵（A Res. 29/3/10）。</p>
<details id="woodcut"><summary>木版の細部とページ全体を見る</summary><div class="plate" data-url="{image}"></div>
<div class="plate-options" hidden><button aria-pressed="true" data-plate="whole">ページ全体</button><button aria-pressed="false" data-plate="detail">木版の細部</button></div>
{link(original,'所蔵本の画像を開く ↗')}</details></figure>'''


def chapter_page(ch, chapters, qs, parts, redirects, cutoff, figures):
    cid, num = ch['id'], int(ch['id'][2:])
    sections, body = [], []
    for kind, value in ch['blocks']:
        if kind in ('heading','subheading'):
            ident = f'section-{len(sections)+1}'
            sections.append((ident,value))
            tag = 'h2' if kind == 'heading' else 'h3'
            body.append(f'<{tag} id="{ident}">{e(value)}</{tag}>')
        elif kind == 'paragraph':
            body.append(paragraph(value))
            pid = value['paragraph_id'].lower()
            if pid in figures:
                body.append(illustration(figures[pid], pid))
            if value['paragraph_id']=='CH22-P004':
                body.append(historical_figure())
        elif kind == 'table':
            body.append(table(value))
        else:
            body.append(f'<p>{e(value.removeprefix("> "))}</p>')
    toc = ''.join('<li>'+link('#'+ident,title)+'</li>' for ident,title in sections)
    questions = ''.join('<li>'+question_item(q,'../../')+'</li>' for q in ch['questions'])
    related, reason = ch['related']
    next_link = (link('../../'+chapter_url(f'CH{num+1:02}'), f'次の章　{chapters[f"CH{num+1:02}"]["title"]} →')
                 if num<30 else link('../../contents/','全体の目次へ →'))
    moves = {('para-'+o.lower()):('para-'+n.lower()) for o,n in redirects.items() if n in ch['paragraphs']}
    status = '章全体の確認を終えました' if ch['accepted'] else 'この章は確認を続けています'
    idx = ch['part']-1
    return f'''<div class="wrap reader" data-chapter="{cid.lower()}" data-title="{e(ch["title"])}" data-moves="{e(json.dumps(moves))}">
<div class="chapter-head" id="chapter-top"><a href="../../contents/#toc-{cid.lower()}">目次</a> ／ 第{ROMAN[idx]}部　{e(parts[idx][1])}
<p class="eyebrow">第{num}章</p><h1>{e(ch["title"])}</h1><p>{status}。</p>
<small>情報の締切　{e(cutoff)}　／　本文の更新　{e(ch["date"])}</small></div>
<p id="link-status" role="status"></p>
<details class="chapter-questions" id="chapter-questions"><summary>この章の5つの問いと確認範囲</summary><ol>{questions}</ol></details>
<div class="reading-grid"><aside class="side"><details id="section-list"><summary>章内目次</summary><ol>{toc}</ol></details>
{link('#chapter-top','章頭へ')}　{link('../../contents/#toc-'+cid.lower(),'目次へ')}</aside>
<div class="prose">{"".join(body)}<nav class="chapter-end" aria-label="次の読書">{next_link}
<p>{e(reason)}</p>{link('../../'+question_url(qs[related]),qs[related]['label'])}</nav></div></div></div>'''


def build(out, ref):
    parts, chapters, redirects, cutoff = load_book(ref)
    figures, entries = load_figures(WEB, chapters)
    qs = {q['id']: q for ch in chapters.values() for q in ch['questions']}
    if qs['Q09-01']['targets'][0] != 'CH09-P001':
        raise ValueError('Cover question lost its verified target')
    out.mkdir(parents=True, exist_ok=True)
    shutil.copytree(WEB/'assets',out/'assets',dirs_exist_ok=True)
    urls = [
        shell(out,'',NAME,cover(parts,chapters,entries),
              'カメレオンの眼や舌のしくみ、色の変化、進化、人との歴史を全6部30章で読むウェブ図鑑。150の問いから本文を開き、段落ごとに出典と確認できた範囲をたどれます。','Book'),
        shell(out,'contents','目次','<div class="wrap contents"><h1>目次</h1><p>全6部・30章・150問</p>'+contents(parts,chapters,'../')+'</div>',
              'カメレオンを知るレオンの総目次。全6部30章の題名と各章の5つの問いを一覧でき、読みたい章や段落を直接開けます。','CollectionPage'),
        shell(out,'questions','問いを探す',search_page(parts,chapters),
              'カメレオンについての150の問いを一覧できます。キーワードや部で絞り込み、対応する本文と出典を読めます。','CollectionPage'),
    ]
    for ch in chapters.values():
        number = int(ch['id'][2:])
        topics = '／'.join(q['label'] for q in ch['questions'])
        description = f'第{number}章「{ch["title"]}」で扱う5つの問い。{topics}。本文には段落ごとの出典を掲載しています。'
        urls.append(shell(out, chapter_url(ch['id']), ch['title'], chapter_page(ch,chapters,qs,parts,redirects,cutoff,figures),
                          description, 'Chapter', number))
    sitemap = ET.Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for url in urls:
        ET.SubElement(ET.SubElement(sitemap, 'url'), 'loc').text = url
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(out/'sitemap.xml', encoding='utf-8', xml_declaration=True)
    guide = [f'# {NAME}', '',
             f'> カメレオンの進化、生態、歴史と文化を読む日本語のウェブ書籍。情報の締切は{cutoff}。',
             '', '段落へのリンクを使うと、引用元の本文と出典を一緒に示せます。'
             '本文には確認中の内容も含まれます。引用時は各段落の出典と取得範囲、問いごとの確認状況を参照してください。',
             '', f'- [目次]({PUBLIC_URL}contents/)', f'- [150の問い]({PUBLIC_URL}questions/)']
    for i, (part, name) in enumerate(parts, 1):
        guide.extend(['', f'## {part} {name}', ''])
        for ch in chapters.values():
            if ch['part'] == i:
                guide.append(f'- [第{int(ch["id"][2:])}章　{ch["title"]}]({PUBLIC_URL}{chapter_url(ch["id"])})')
    (out/'llms.txt').write_text('\n'.join(guide) + '\n', encoding='utf-8')
    report = dict(revision=ref, parts=len(parts), chapters=len(chapters), questions=len(qs),
                  paragraphs=sum(len(ch['paragraphs']) for ch in chapters.values()),
                  citations=sum(len(p['sources']) for ch in chapters.values() for p in ch['paragraphs'].values()),
                  unmapped=[q['id'] for q in qs.values() if not q['targets']],
                  accepted_questions=[q['id'] for q in qs.values() if q['scope']],
                  accepted_chapters=[c['id'] for c in chapters.values() if c['accepted']], redirects=len(redirects))
    (out/'edition.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=ROOT/'_site')
    args = parser.parse_args()
    inputs = ['docs/research', 'research', ':(exclude)docs/research/validation-policy.json']
    ref = subprocess.check_output(['git','log','--first-parent','-1','--format=%H','--',*inputs],
                                  cwd=ROOT,text=True).strip()
    subprocess.run(['git','diff','--quiet',ref,'--',*inputs],cwd=ROOT,check=True)
    build(args.out, ref)
