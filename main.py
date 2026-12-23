from pathlib import Path

ENTRY = """[subject] at eye level, morning side-light, plain backdrop, its shadow across one chipped blue tile
one chipped blue tile"""

for folder in (Path("/output"), Path("output")):
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")
        break
    except OSError:
        continue
