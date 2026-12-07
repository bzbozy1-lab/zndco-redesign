"""Export delivery sizes without changing any original or supplied photographs."""
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parents[1] / 'assets'
media = root / 'media'
work = {
    media / 'building-site.webp': (480, 800),
    media / 'warehouse-handling.webp': (480, 800),
    media / 'cafe-interior.webp': (480, 800),
    media / 'operations-yard.webp': (480,),
    media / 'fleet-panorama.webp': (480,),
    root / 'catering-meals.webp': (480,),
}
for file, widths in work.items():
    with Image.open(file) as src:
        for w in widths:
            img = src.resize((w, round(src.height * w / src.width)), Image.Resampling.LANCZOS)
            img.save(file.with_name(f'{file.stem}-{w}.webp'), 'WEBP', quality=81, method=6)
