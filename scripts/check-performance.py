"""Check the assets that the first HTML response makes discoverable."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json

ROOT = Path(__file__).resolve().parents[1]
class Inspect(HTMLParser):
    def __init__(self,path):
        super().__init__()
        self.path=path
        self.styles=0
        self.foot=False
        self.mono=0
        self.blocking=[]
        self.prefetch=False
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='footer':self.foot=True
        if self.foot and tag=='path' and a.get('fill')=='currentColor':self.mono+=1
        if tag=='link' and a.get('rel')=='stylesheet':self.styles+=1
        if tag=='script' and a.get('type')=='speculationrules':self.prefetch=True
        if tag=='script' and 'src' in a and not ('defer' in a or 'async' in a):self.blocking.append(a['src'])
        if tag=='img':
            assert a.get('width') and a.get('height'), self.path
            assert not (a.get('loading')=='lazy' and a.get('fetchpriority')=='high'), self.path
            for item in a.get('srcset','').split(','):
                if item.strip():
                    href=item.split()[0]
                    assert (self.path.parent/urlsplit(href).path).is_file(),(self.path,href)
    def handle_endtag(self,tag):
        if tag=='footer':self.foot=False

files=[*ROOT.glob('*.html'),*(ROOT/'en').glob('*.html')]
for f in files:
    p=Inspect(f)
    assert p.mono==2 and p.prefetch and not p.blocking, (f,p.blocking)
    assert p.styles<=4
assert Inspect(ROOT/'index.html').styles == 2
font_before=sum((ROOT/f'assets/kufi-{w}.woff').stat().st_size for w in (400,800))
font_after=sum((ROOT/f'assets/kufi-{w}.woff2').stat().st_size for w in (400,800))
print(json.dumps(dict(pages=len(files),homepage_styles=2,blocking_js=0,arabic_fonts_before=font_before,
    arabic_fonts_after=font_after,catering_mobile_before=(ROOT/'assets/catering-meals-small.webp').stat().st_size,
    catering_480=(ROOT/'assets/catering-meals-480.webp').stat().st_size)))
