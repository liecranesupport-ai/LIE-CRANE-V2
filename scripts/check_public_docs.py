#!/usr/bin/env python3
"""Check active public documentation against the current release."""
import re
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
VERSION = "2.5.0"
BASE = "https://github.com/liecranesupport-ai/LIE-CRANE-V2"
RELEASE = f"{BASE}/releases/tag/v{VERSION}"
APK = f"{BASE}/releases/download/v{VERSION}/{VERSION}_liccon3.apk"
DIGEST = "51ccd456394d99fc312d400de8a143958af35708666b2d7a69507d11cbad6839"
ACTIVE = ["README.md","docs/FAQ.md","docs/llms.txt","docs/ios/index.html","docs/AI_DISCOVERY.md","docs/MEDIA_KIT.md","docs/LIEBHERR_DAILY_CODE_CALCULATOR.md","docs/FACEBOOK_LAUNCH.md","docs/INSTALL.md","docs/index.html","docs/ar/index.html"]
errors = []
for path in ACTIVE:
    content = (ROOT / path).read_text(encoding="utf-8")
    if re.search(r"releases/(?:tag|download)/LIECRANEV2|V2\.2\.4\.apk|52edb324d7a5e7d335fdb9d8403fabee0d16c2cdc5ad599d9da5909080304b16", content):
        errors.append(f"{path}: stale release link or checksum")
    for link in re.findall(r"https://github\.com/liecranesupport-ai/LIE-CRANE-V2/releases/download/[^\s<>\"')]+", content):
        if link != APK:
            errors.append(f"{path}: unexpected download {link}")
for path in ["README.md", "docs/INSTALL.md", "docs/FAQ.md", "docs/index.html", "docs/ar/index.html"]:
    content = (ROOT / path).read_text(encoding="utf-8")
    if APK not in content or RELEASE not in content:
        errors.append(f"{path}: current APK or release link missing")
for path in ["docs/INSTALL.md", "docs/FAQ.md", "docs/ar/index.html"]:
    if DIGEST not in (ROOT / path).read_text(encoding="utf-8"):
        errors.append(f"{path}: current digest missing")
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.anchors = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                errors.append(f"duplicate id {a['id']}")
            self.ids.add(a["id"])
        if tag == "a" and a.get("href", "").startswith("#"):
            self.anchors.append(a["href"][1:])
for path in ["docs/index.html", "docs/ar/index.html", "docs/ios/index.html"]:
    page = Page()
    page.feed((ROOT / path).read_text(encoding="utf-8"))
    for anchor in page.anchors:
        if anchor and anchor not in page.ids:
            errors.append(f"{path}: missing anchor #{anchor}")
    if path != "docs/ios/index.html":
        for section in ["verification", "features", "demo", "install", "trial", "faq"]:
            if section not in page.ids:
                errors.append(f"{path}: missing section {section}")
if errors:
    raise SystemExit("\n".join(errors))
print("Public documentation consistency checks passed.")
