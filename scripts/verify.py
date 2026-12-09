"""Check the deployable site without any third-party Python packages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
import re
import sys

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'site'


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.resources = []
        self.external = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ('src', 'href'):
            url = attrs.get(key)
            if not url:
                continue
            if url.startswith(('https://', 'http://')):
                assert tag == 'a', f'External runtime dependency: {url}'
                assert attrs.get('target') == '_blank', f'Missing external-link target: {url}'
                assert 'noopener' in attrs.get('rel', ''), f'Missing opener protection: {url}'
                self.external.append(url)
            else:
                assert url.startswith('./'), f'Nonportable local path: {url}'
                self.resources.append(url)


page = Page()
page.feed((ROOT / 'index.html').read_text())
for url in page.resources:
    target = (ROOT / unquote(urlparse(url).path)).resolve()
    assert target.is_relative_to(ROOT), f'Escaping site directory: {url}'
    assert target.is_file() and target.stat().st_size, f'Missing asset: {url}'

for url in re.findall(r'url\([\'"]?([^\)\'"]+)', (ROOT / 'styles.css').read_text()):
    assert not url.startswith(('/', 'http')), f'Nonportable CSS dependency: {url}'
    assert (ROOT / url).is_file(), f'Missing CSS image: {url}'

required = {
    'https://x.com/oojpo__',
    'https://www.instagram.com/genkai_gohansan?srtk=ZXlmaW8wN3gya3Fq&utm_source=qr/',
    'https://www.youtube.com/@genkai_gohansan',
    'https://maemukicareer.jp/register/2bxi/8ss9',
}
assert required.issubset(page.external), 'A reference link is missing or changed'
assert not any('placeholder' in u or 'example.com' in u for u in page.external)
assert not any(ROOT.rglob('.env*')), 'Unexpected environment file'
assert not any(ROOT.rglob('node_modules')), 'Unexpected dependencies directory'
print(f'PASS: {len(page.resources)} local references, CSS assets, 4 original links, portable paths, no external runtime dependencies')
