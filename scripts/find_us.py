"""Bilingual social directory and a public city-level map."""
from html import escape as esc
from json import loads
from pathlib import Path
from urllib.parse import urlsplit, urlencode

ROOT = Path(__file__).resolve().parents[1]
CHANNELS = loads((ROOT/'content/contact-channels.json').read_text(encoding='utf-8'))
PROVIDERS = {
    'x': {'x.com','www.x.com','twitter.com','www.twitter.com'},
    'youtube': {'youtube.com','www.youtube.com'},
    'linkedin': {'linkedin.com','www.linkedin.com'},
}
def official_url(key, value):
    if not value:
        return None
    url = urlsplit(value)
    if url.scheme != 'https' or url.netloc not in PROVIDERS[key] or not url.path.strip('/'):
        raise ValueError(f'Invalid official channel URL for {key}')
    return value

CITY_MAP = 'https://www.openstreetmap.org/#map=12/24.1554/47.3346'
CITY_EMBED = 'https://www.openstreetmap.org/export/embed.html?' + urlencode({
    'bbox': '47.242,24.092,47.428,24.218', 'layer': 'mapnik'
})
OUT = '<svg viewBox="0 0 20 20" class="reach-arrow" aria-hidden="true"><path d="M6 14l8-8M7 6h7v7"/></svg>'
PIN = '<svg viewBox="0 0 48 48" class="reach-pin" aria-hidden="true"><path d="M24 43 11 27a16 16 0 1 1 26 0L24 43Z"/><circle cx="24" cy="18" r="5"/><path d="M19 44h10"/></svg>'
CUTS = '<path class="reach-icon-frame" d="M6 49V22L22 6h30l6 6v30L42 58H15Z"/><path class="reach-icon-cut" d="M6 25 25 6h-3L6 22Zm36 33 16-16v-5L37 58Z"/>'
ICONS = {
    # Custom pictograms: cross-axis, video frame and a professional network.
    'x': '<path class="reach-icon-main" d="M18 17h9l19 30h-9ZM46 17h-5L18 47h5Z"/><path class="reach-icon-point" d="M44 18h5v5h-5z"/>',
    'youtube': '<path class="reach-icon-main" d="M18 19h26l4 4v18l-4 4H16V23ZM28 25v14l11-7Z" fill-rule="evenodd"/><path class="reach-icon-point" d="M19 48h18l-3 3H16z"/>',
    'linkedin': '<path class="reach-icon-main" d="M16 27h8v21h-8zm0-11h8v7h-8zm13 11h7v4l5-4 7 3v18h-8V36l-4 3v9h-7z"/><path class="reach-icon-point" d="M43 16h6v6h-6z"/>'
}
COPY = {
    'ar': dict(title='وجهتك إلى زند الهنا', lead='قنوات الشركة وموقعها في مكان واحد.',
        channels='قنواتنا', soon='قريبًا', open='افتح القناة', city='الخرج، منطقة الرياض',
        map_title='خريطة مدينة الخرج', map_button='عرض الخريطة التفاعلية', map_link='افتح في OpenStreetMap',
        map_note='الخريطة تعرض مدينة الخرج، لا نقطة المقر. تواصل معنا قبل الزيارة.',
        directions='اتصل للاستفسار عن الموقع', label=('إكس (تويتر)','يوتيوب','لينكدإن'),
        detail=('أخبار الشركة ومشاركاتها','أعمال الشركة بالفيديو','الشراكات والأخبار المهنية')),
    'en': dict(title='Find ZNDCO', lead='Find our channels and location in one place.',
        channels='Our channels', soon='Coming soon', open='Open channel', city='Al Kharj, Riyadh Region',
        map_title='Map of Al Kharj', map_button='Show interactive map', map_link='Open in OpenStreetMap',
        map_note='This map shows Al Kharj, not the office pin. Please contact us before visiting.',
        directions='Call for directions', label=('X (Twitter)','YouTube','LinkedIn'),
        detail=('Company news and events','Our work on video','Partnerships and business updates'))
}
def social_icon(key):
    return f'<svg viewBox="0 0 64 64" class="reach-icon reach-icon--{key}" aria-hidden="true" focusable="false">{CUTS}{ICONS[key]}</svg>'

def reach_section(lang):
    t = COPY[lang]
    channels = []
    for i,key in enumerate(PROVIDERS):
        url=official_url(key, CHANNELS.get(key))
        name,detail=t['label'][i],t['detail'][i]
        status=f'<span class="reach-channel-status">{t["open"]}{OUT}</span>' if url else f'<span class="reach-channel-status">{t["soon"]}</span>'
        inner=f'{social_icon(key)}<span class="reach-channel-copy"><strong>{name}</strong><small>{detail}</small></span>{status}'
        card=(f'<a class="reach-channel" href="{esc(url)}" rel="external">{inner}</a>' if url else
              f'<div class="reach-channel reach-channel--pending">{inner}</div>')
        channels.append(f'<li>{card}</li>')
    return f'''<section class="reach" id="find-us" aria-labelledby="reach-title">
 <div class="wrap band">
  <header class="reach-header"><h2 id="reach-title">{t['title']}</h2><p>{t['lead']}</p></header>
  <div class="reach-grid">
   <div class="reach-directory"><h3>{t['channels']}</h3><ul>{''.join(channels)}</ul></div>
   <div class="reach-map">
    <div class="reach-map-art" data-reach-map data-map-src="{esc(CITY_EMBED)}" data-map-title="{t['map_title']}">
     <svg class="reach-bearing" viewBox="0 0 440 230" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M-20 200 142 38H316L474 196M12 229 165 77H297L449 229M81 242 200 124h65l119 118M188 7v61m-30-31h60M397 27v69m-34-35h68M49 120v-62m-31 31h62"/></svg>
     <div class="reach-map-placeholder">{PIN}<p>{t['city']}</p><button type="button" data-map-open aria-controls="reach-map-view" hidden>{t['map_button']}</button></div>
     <div id="reach-map-view" data-map-view hidden></div>
    </div>
    <div class="reach-map-info"><h3>{t['map_title']}</h3><p>{t['map_note']}</p>
      <div class="reach-map-links"><a class="reach-external" href="{CITY_MAP}" rel="external">{t['map_link']}{OUT}</a>
       <a href="tel:+966534000400">{t['directions']}</a></div>
    </div>
   </div>
  </div>
 </div>
</section>'''
