from pathlib import Path

ENTRY = """[subject] at eye level, morning light, plain backdrop, one blue tile
one blue tile"""

for folder in (Path("/output"), Path("output")):
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")
        break
    except OSError:
        continue
