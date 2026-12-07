"""Inline the markdown sources into index.html."""
from pathlib import Path

root = Path(__file__).parent
src = root / "src"
data = "\n\n".join((src / f).read_text() for f in ["skills.md", "supports.md", "items.md"])
analysis = (src / "analysis.md").read_text()
html = (src / "template.html").read_text().replace("{{DATA}}", data).replace("{{ANALYSIS}}", analysis)
(root / "index.html").write_text(html)
print("wrote", root / "index.html", len(html), "bytes")
