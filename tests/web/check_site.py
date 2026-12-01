"""Check every generated fragment and asset on the repository-prefixed Pages site."""
from collections import Counter
from gzip import compress
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree as ET

from serve import OUT, PREFIX


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.sources = [], [], []
        self.canonicals, self.metadata, self.entities = [], {}, []
        self.in_schema = False
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonicals.append(attrs['href'])
        if tag == 'meta':
            self.metadata[attrs.get('name') or attrs.get('property')] = attrs.get('content')
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.in_schema = True
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if 'data-source' in attrs:
            self.sources.append(attrs['data-source'])
        for key in ('href','src'):
            if key in attrs:
                self.links.append(attrs[key])
        for candidate in attrs.get('srcset','').split(','):
            if candidate.strip():
                self.links.append(candidate.split()[0])

    def handle_data(self, data):
        if self.in_schema:
            self.entities.append(json.loads(data))

    def handle_endtag(self, tag):
        if tag == 'script':
            self.in_schema = False


def run():
    base = 'https://example.org' + PREFIX
    pages = {p.relative_to(OUT): Page(p) for p in OUT.rglob('*.html')}
    assert len(pages) == 33
    public = 'https://chameleonjp-lab.github.io' + PREFIX
    expected_urls = {public + p.as_posix().removesuffix('index.html') for p in pages}
    locations = ET.parse(OUT/'sitemap.xml').findall('{*}url/{*}loc')
    assert len(locations) == len(expected_urls) and {loc.text for loc in locations} == expected_urls
    guide_urls = re.findall(r'^- \[.+?\]\((https://[^)]+)\)$', (OUT/'llms.txt').read_text(), re.M)
    assert set(guide_urls) == expected_urls - {public} and len(guide_urls) == len(pages) - 1
    assert len({p.metadata['description'] for p in pages.values()}) == len(pages)
    links, paras, sources = 0, set(), Counter()
    for path, page in pages.items():
        url = public + path.as_posix().removesuffix('index.html')
        assert page.canonicals == [url] and page.metadata['og:url'] == url, path
        entity, = page.entities
        assert entity['url'] == url and entity['description'] == page.metadata['description'], path
        assert page.metadata['og:description'] == entity['description'] and entity['inLanguage'] == 'ja'
        if path.parts[0] == 'chapters':
            assert entity['@type'] == 'Chapter' and entity['position'] == int(path.parts[1][2:])
            assert entity['isPartOf']['@id'] == public + '#book'
        assert len(page.ids) == len(set(page.ids)), f'Duplicate ID in {path}'
        for anchor in page.ids:
            if anchor.startswith('para-'):
                assert anchor not in paras, anchor
                paras.add(anchor)
        sources.update(page.sources)
        for link in page.links:
            dest = urlsplit(urljoin(base + path.as_posix(),link))
            assert dest.scheme in ('http','https'), link
            if dest.netloc != 'example.org':
                continue
            assert dest.path.startswith(PREFIX), (path,link)
            target = Path(unquote(dest.path[len(PREFIX):]))
            if (OUT/target).is_dir():
                target /= 'index.html'
            assert (OUT/target).is_file(), (path,link)
            if dest.fragment:
                assert unquote(dest.fragment) in pages[target].ids, (path,link)
            links += 1
    report = json.loads((OUT/'edition.json').read_text())
    assert len(paras) == report['paragraphs'] and sum(sources.values()) == report['citations']
    assert len([s for s in pages[Path('questions/index.html')].ids if s.startswith('find-Q')]) == 150
    # Compare the emitted text/order and every old-style note to the actual chapter.
    root = OUT.parent
    current = root/'docs/research/current-reading.md'
    for cid, path in re.findall(r'\| (CH\d+) \| \[[^\]]+\]\(([^)]+)\)',current.read_text()):
        source = (current.parent/path).read_text()
        dest = Path('chapters')/cid.lower()/'index.html'
        original = re.findall(r'<a id="(para-[^"]+)"></a>\s+(.+?)\[\^[^\]]+\]',source,re.S)
        assert [a for a,_ in original] == [a for a in pages[dest].ids if a.startswith('para-')], cid
        from html import escape
        rendered = (OUT/dest).read_text()
        for anchor, text in original:
            assert '<p>'+escape(text)+'</p>' in rendered, (cid,anchor)
        for pid, note in re.findall(r'^\[\^([^\]]+)\]: (.+)$',source,re.M):
            ids = re.findall(r'\[(S-B[^\]]+)\]',note)
            if ids:
                article = rendered.split('id="sources-para-'+pid.lower()+'"',1)[1].split('</article>',1)[0]
                assert re.findall(r'data-source="([^"]+)"',article) == ids, pid
    home = (OUT/'index.html').read_text()
    assert all(v in home for v in ['Mkrc85','Chamaeleo chamaeleon','CC BY-SA 4.0','Chameleon_in_close-up.jpg'])
    assets = [OUT/'index.html', OUT/'assets/reader.css',OUT/'assets/reader.js']
    eye = max(p.stat().st_size for p in (OUT/'assets').glob('eye-*.webp'))
    assert max(p.stat().st_size for p in (OUT/'assets').rglob('*.webp')) <= 240000
    figures = json.loads((root/'web/figures.json').read_text())
    for figure in figures:
        if figure.get('kind') == 'diagram':
            asset = OUT/'assets'/figure['image']
            header = asset.read_bytes()[:12]
            assert asset.suffix == '.webp' and header[:4] == b'RIFF' and header[8:] == b'WEBP', asset
            assert figure['source'] == '#sources-para-' + figure['targets'][0], asset
    expected_figures = Counter('fig-' + pid for f in figures for pid in f['targets'])
    assert Counter(i for page in pages.values() for i in page.ids if i.startswith('fig-')) == expected_figures
    transfer = (sum(len(compress(p.read_bytes())) for p in assets) + eye
                + sum((OUT/'assets'/f['thumbnail']).stat().st_size for f in figures if 'entry' in f))
    assert transfer <= 600000
    def luminance(color):
        values = [int(color[i:i+2],16)/255 for i in (0,2,4)]
        linear = [v/12.92 if v<=0.04045 else ((v+.055)/1.055)**2.4 for v in values]
        return sum(a*b for a,b in zip(linear,(.2126,.7152,.0722)))
    for fg,bg in [('172b24','f6f3e8'),('275648','f6f3e8'),('172b24','cee48b'),
                  ('4b6054','f6f3e8'),('4b6054','e9ebdc'),('275648','e9ebdc')]:
        lo,hi=sorted([luminance(fg),luminance(bg)])
        assert (hi+.05)/(lo+.05)>=4.5,(fg,bg)
    print(f'{len(pages)} pages, {links} internal links and assets, {len(paras)} paragraphs, '
          f'{sum(sources.values())} citations ({len(sources)} distinct source IDs), cover ≤ {transfer} bytes')


if __name__ == '__main__':
    run()
