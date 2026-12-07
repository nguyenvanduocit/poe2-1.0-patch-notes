"""Inline the markdown sources into index.html."""
from pathlib import Path

root = Path(__file__).parent
src = root / "src"
parts = ["overview.md", "skills.md", "supports.md", "items.md", "misc.md"]
data = "\n\n".join((src / f).read_text() for f in parts)
analysis = (src / "analysis.md").read_text()
html = (src / "template.html").read_text().replace("{{DATA}}", data).replace("{{ANALYSIS}}", analysis)
(root / "index.html").write_text(html)
print("wrote", root / "index.html", len(html), "bytes")
