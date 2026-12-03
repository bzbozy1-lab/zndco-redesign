from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

root=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self,path):
  super().__init__(); self.ids=set(); self.refs=[]; self.h1=0; self.lang=None; self.dir=None; self.alt=None
  self.feed(path.read_text(encoding='utf-8'))
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='html': self.lang=d['lang']; self.dir=d['dir']
  if tag=='h1': self.h1+=1
  if 'id' in d:
   assert d['id'] not in self.ids, d['id']
   self.ids.add(d['id'])
  for key in ('href','src'):
   if key in d: self.refs.append(d[key])
  if tag=='link' and d.get('rel')=='alternate': self.alt=d['href']

names=('index','about','sectors','catering','construction','logistics','fleet','hospitality','projects','careers','contact')
urls=[f'{prefix}{name}.html' for prefix in ('','en/') for name in names]
pages={root/url:Page(root/url) for url in urls}
for path,page in pages.items():
 assert page.h1==1
 assert (page.lang,page.dir)==(('en','ltr') if path.parent.name=='en' else ('ar','rtl'))
 assert {'main','contact'}<=page.ids
 assert (path.parent/page.alt).resolve() in pages
 paired=(path.parent/page.alt).resolve()
 assert (paired.parent/pages[paired].alt).resolve()==path
 assert pages[paired].lang != page.lang
 for ref in page.refs:
  u=urlsplit(ref)
  if u.scheme in ('tel','mailto'): continue
  assert not u.scheme and not u.netloc, f'Unexpected remote dependency: {ref}'
  target=(path.parent/u.path).resolve() if u.path else path
  assert root in target.parents and target.is_file(), (path,ref)
  if u.fragment: assert target in pages and u.fragment in pages[target].ids,(path,ref)
print(f'Verified {len(pages)} pages, language/reading direction, reciprocal links, local assets and target anchors.')
