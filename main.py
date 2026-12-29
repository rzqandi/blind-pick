import os, pathlib
src = pathlib.Path(__file__).with_name("passage.txt")
if not src.exists():
    raise SystemExit("passage.txt missing: entry must be the site-returned passage, word for word")
text = src.read_text()
os.makedirs("/output", exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(text)
