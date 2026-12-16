import json
from pathlib import Path

PATH = Path(__file__).parent
EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif"}

src_dir = PATH.joinpath("src")

print(src_dir, src_dir.exists())

themes = [f.name for f in src_dir.iterdir() if f.is_dir()]
print(themes)

manifest = {}
for folder in src_dir.iterdir():
    if not folder.is_dir():
        continue
    manifest[folder.name] = sorted([f.name for f in folder.iterdir() if f.suffix.lower() in EXTENSIONS])

print(manifest)

json_text = json.dumps(manifest, indent=2)
js_text = f"const MANIFEST = {json_text};\n"

json_path = PATH.joinpath("manifest.js").write_text(js_text, encoding="utf-8")
total = sum(len(files) for files in manifest.values())
print(f"{len(manifest.keys())} themes and {total} pictures were written")