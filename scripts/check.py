from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from find_us import CITY_MAP, CHANNELS, official_url
public_links={CITY_MAP,*[official_url(k,v) for k,v in CHANNELS.items() if v]}

root=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self,path):
  super().__init__(); self.ids=set(); self.refs=[]; self.h1=0; self.lang=None; self.dir=None; self.alt=None; self.studio=None
  self.feed(path.read_text(encoding='utf-8'))
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='html': self.lang=d['lang']; self.dir=d['dir']
  if tag=='h1': self.h1+=1
  if 'id' in d:
   assert d['id'] not in self.ids, d['id']
   self.ids.add(d['id'])
  for key in ('href','src'):
   if key=='href' and tag=='a' and d.get('id')=='studio-credit': self.studio=d[key]
   elif key in d: self.refs.append(d[key])
  if tag=='link' and d.get('rel')=='alternate': self.alt=d['href']

names=('index','about','sectors','catering','construction','logistics','fleet','hospitality','projects','careers','contact','brand','news','achievements')
urls=[f'{prefix}{name}.html' for prefix in ('','en/') for name in names]
pages={root/url:Page(root/url) for url in urls}
for path,page in pages.items():
 assert page.h1==1
 assert (page.lang,page.dir)==(('en','ltr') if path.parent.name=='en' else ('ar','rtl'))
 assert {'main','contact','studio-credit'}<=page.ids
 assert page.studio=='https://awar-studio.usefulash2.chatgpt.site/'
 assert (path.parent/page.alt).resolve() in pages
 paired=(path.parent/page.alt).resolve()
 assert (paired.parent/pages[paired].alt).resolve()==path
 assert pages[paired].lang != page.lang
 assert page.ids==pages[paired].ids,(path,'mismatched translation anchors')
 for ref in page.refs:
  u=urlsplit(ref)
  if u.scheme in ('tel','mailto') or ref in public_links: continue
  assert not u.scheme and not u.netloc, f'Unexpected remote dependency: {ref}'
  target=(path.parent/u.path).resolve() if u.path else path
  assert root in target.parents and target.is_file(), (path,ref)
  if u.fragment: assert target in pages and u.fragment in pages[target].ids,(path,ref)
for folder in (root,root/'en'):
 contact=pages[folder/'contact.html']
 assert {'find-us','reach-title','reach-map-view'} <= contact.ids
 assert CITY_MAP in contact.refs
print(f'Verified {len(pages)} pages, language/reading direction, reciprocal links, local assets and target anchors.')

from csv import DictReader
redirects=list(DictReader((root/'docs/legacy-redirects.csv').open(encoding='utf-8')))
assert len(redirects)==26 and len({r['current_path'] for r in redirects})==26
for r in redirects:
 u=urlsplit(r['proposed_path'])
 target=(root/(u.path.strip('/') or 'index.html')).resolve()
 assert target in pages,(r,target)
 if u.fragment: assert u.fragment in pages[target].ids,r
 assert r['action'] in ('keep','redirect')
print(f'Checked all {len(redirects)} proposed migration entries and destination anchors.')
