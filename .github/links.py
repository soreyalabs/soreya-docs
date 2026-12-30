"""Checks that every relative link in the Markdown files points to a file, and to a heading that exists."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
slug = lambda h: re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-")
heads = lambda p: {slug(h) for h in re.findall(r"^#+ (.+)$", p.read_text("utf-8"), re.M)}
bad = []
for f in ROOT.rglob("*.md"):
    for link in re.findall(r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"', f.read_text("utf-8")):
        url = "".join(link)
        if re.match(r"[a-z]+:", url):
            continue
        path, _, anchor = url.partition("#")
        to = (f.parent / path) if path else f
        if not to.exists() or (anchor and anchor not in heads(to)):
            bad.append(f"{f.relative_to(ROOT)}: {url}")
print("\n".join(bad) or "all links resolve")
sys.exit(bool(bad))
