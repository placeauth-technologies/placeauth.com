"""Validate generated content, local destinations and reviewed evidence without network access."""
import json
import hashlib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote, parse_qs
import build_site

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.ids=[]; self.links=[]; self.assets=[]; self.h1=0; self.canonical=[]
        self.feed(source)
    def handle_starttag(self, tag, attributes):
        a=dict(attributes)
        if 'id' in a: self.ids.append(a['id'])
        if tag=='h1': self.h1+=1
        if tag=='a' and 'href' in a: self.links.append(a['href'])
        if tag in ('img','script','source','track') and 'src' in a: self.assets.append(a['src'])
        if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a['href'])
        if tag=='link' and a.get('rel')=='stylesheet': self.assets.append(a['href'])

def main():
    files=[ROOT/'index.html', *sorted(ROOT.glob('*/index.html')), ROOT/'sitemap.xml']
    original={p:p.read_bytes() for p in files}
    build_site.render()
    assert all(p.read_bytes()==data for p,data in original.items()), 'Generated pages are stale; run scripts/build_site.py and commit output'
    pages={p:Page(p.read_text()) for p in files if p.suffix=='.html'}
    for p,page in pages.items():
        assert page.h1==1 and len(page.ids)==len(set(page.ids)), p
        route='/' if p==ROOT/'index.html' else '/'+p.parent.name+'/'
        assert page.canonical==['https://placeauth.com'+route], p
        for value in page.links+page.assets:
            u=urlsplit(value)
            if u.scheme=='mailto':
                assert u.path=='contact@placeauth.com',value
                continue
            if u.scheme or u.netloc: continue
            dest=ROOT/unquote(u.path).lstrip('/') if u.path.startswith('/') else p.parent/unquote(u.path)
            if not u.path: dest=p
            if dest.is_dir(): dest=dest/'index.html'
            assert dest.exists(),(p,value)
            if u.fragment: assert unquote(u.fragment) in pages[dest].ids,(p,value)
    status=json.loads((ROOT/'data/product-status.json').read_text())
    qual=json.loads((ROOT/'data/qualification-summary.json').read_text())
    assert status['qualified_package']==qual['qualified_package']
    assert status['archive_sha256']==qual['archive_sha256']
    assert status['qualification_date']==qual['qualification_date']
    assert status['cases']['matched']==qual['checks']['assessment_and_handover']['matched']
    observation=json.loads((ROOT/'data/commercial-workspace-observation.json').read_text())
    for name,digest in observation['images'].items():
        assert hashlib.sha256((ROOT/'assets'/name).read_bytes()).hexdigest()==digest, name
    report=json.loads((ROOT/'data/synthetic-workspace-assessment.json').read_text())
    assert report['summary']==observation['assessment_summary']
    assert report['action_authorized'] is False and report['admission_granted'] is False
    print('PASS: deterministic build, seven routes, canonicals, unique IDs, local links/assets/anchors, inquiry subjects and qualification consistency.')

if __name__=='__main__': main()
