"""Render static pages from shared navigation and reviewed product evidence. No runtime build service."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUS = json.loads((ROOT / 'data/product-status.json').read_text())
NAV = [('/#platform', 'Product'), ('/integration/', 'Integration'), ('/design-partners/', 'Design partners'), ('/investors/', 'Investors')]
BRAND = '<a class="brand" href="/" aria-label="PlaceAuth Technologies home"><img class="brand-mark" src="/placeauth-emblem-light.png" width="36" height="36" alt=""><span class="brand-copy"><span class="brand-name">placeauth</span><span class="brand-subtitle">TECHNOLOGIES</span></span></a>'

def header(route):
    links = ''.join(f'<a href="{href}"'+(' aria-current="page"' if href == route else '')+f'>{label}</a>' for href, label in NAV)
    return f'''<a class="skip-link" href="#main">Skip to content</a><header class="site-header"><div class="container header-inner">{BRAND}<nav class="desktop-nav" aria-label="Main navigation">{links}</nav><a class="header-cta" href="https://demo.placeauth.com">Explore live demo</a><button class="mobile-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-navigation">☰</button></div><nav class="mobile-nav" id="mobile-navigation" aria-label="Mobile navigation" hidden>{links}<a href="/why-placeauth/">Why PlaceAuth</a><a href="/assessment/">Integration assessment</a><a href="/#contact">Contact</a></nav></header>'''

def footer():
    return f'''<footer class="site-footer"><div class="container footer-top"><div>{BRAND}<p class="footer-tagline">The authorization layer<br>for physical AI.</p></div><div class="footer-links"><div><span class="footer-label">EXPLORE</span><a href="https://demo.placeauth.com">Interactive demo</a><a href="/integration/">Integration</a><a href="/design-partners/">Design partners</a><a href="/why-placeauth/">Why PlaceAuth</a><a href="/assessment/">$1,500 assessment</a><a href="/investors/">Investor information</a><a href="/evidence/">Technical evidence</a><a href="/#contact">Contact</a></div><div><span class="footer-label">OPEN ECOSYSTEM</span><a href="https://placeauth.org">PlaceAuth Foundation ↗</a><a href="https://github.com/placeauth/spatial-policy-protocol/blob/main/spec/SPP-0.1.md">Normative SPP 0.1 ↗</a></div></div></div><div class="container footer-bottom"><span>© <span id="year">2026</span> PlaceAuth Technologies, Inc.</span><span>Independent commercial company · Foundation governance is separate</span></div></footer>'''

def render():
    import re
    from build_evaluation_kit import build
    build()
    for template in sorted((ROOT / 'templates').glob('*.html')):
        name = template.stem
        route = '/' if name == 'home' else f'/{name}/'
        target = ROOT / 'index.html' if name == 'home' else ROOT / name / 'index.html'
        source = template.read_text()
        source = re.sub(r'<header class="site-header">.*?</header>', lambda _: header(route), source, flags=re.S)
        source = re.sub(r'<footer class="site-footer">.*?</footer>', lambda _: footer(), source, flags=re.S)
        source = source.replace('<main>', '<main id="main">').replace('styles.css?v=mobile-video-2', 'styles.css?v=investor-readiness-1')
        source = source.replace('</head>', '<link rel="stylesheet" href="/visual.css?v=brand-expression-1">\n</head>')
        source = re.sub(r'<body([^>]*)>', lambda m: '<body'+m[1]+' data-page="'+name+'">', source, count=1)
        count = iter(range(1, 50))
        source = re.sub(r'<div class="section-heading">', lambda _: '<div class="section-heading" data-section="'+str(next(count)).zfill(2)+'">', source)
        source = source.replace('{{development_version}}', STATUS['development_version']).replace('{{qualified_package}}', STATUS['qualified_package']).replace('{{qualification_date}}', STATUS['qualification_date']).replace('{{public_demo_version}}', STATUS['public_demo_version'])
        assert '{{' not in source, f'Unresolved token: {template}'
        target.parent.mkdir(exist_ok=True)
        target.write_text(source)
    routes = ['/' if t.stem == 'home' else f'/{t.stem}/' for t in sorted((ROOT / 'templates').glob('*.html'))]
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>https://placeauth.com{route}</loc></url>\n' for route in routes)+'</urlset>\n')

if __name__ == '__main__':
    render()
