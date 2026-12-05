#!/usr/bin/env python3
"""Check active public documentation against the current release."""
import re
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import argparse
import hashlib
import time
from urllib.request import Request, urlopen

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
for path in ["README.md", "docs/INSTALL.md", "docs/FAQ.md", "docs/index.html", "docs/ar/index.html"]:
    if DIGEST not in (ROOT / path).read_text(encoding="utf-8"):
        errors.append(f"{path}: current digest missing")
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.anchors = []
        self.sections = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                errors.append(f"duplicate id {a['id']}")
            self.ids.add(a["id"])
        if tag == "section" and a.get("id"):
            self.sections.append(a["id"])
        for attr in ("href", "src", "poster"):
            if a.get(attr):
                self.links.append(a[attr])
        if tag == "a" and a.get("href", "").startswith("#"):
            self.anchors.append(a["href"][1:])
pages = {}
for path in ["docs/index.html", "docs/ar/index.html", "docs/ios/index.html"]:
    page = Page()
    page.feed((ROOT / path).read_text(encoding="utf-8"))
    pages[(ROOT / path).resolve()] = page
    for anchor in page.anchors:
        if anchor and anchor not in page.ids:
            errors.append(f"{path}: missing anchor #{anchor}")
    if path != "docs/ios/index.html":
        for section in ["verification", "features", "demo", "install", "trial", "faq"]:
            if section not in page.ids:
                errors.append(f"{path}: missing section {section}")
expected = ["verification", "features", "demo", "install", "trial", "faq", "community"]
for path in ["docs/index.html", "docs/ar/index.html"]:
    if pages[(ROOT / path).resolve()].sections != expected:
        errors.append(f"{path}: unexpected section order")
for source, page in pages.items():
    for link in page.links:
        target = urlsplit(link)
        if target.scheme or target.netloc:
            continue
        local = (source.parent / unquote(target.path)).resolve() if target.path else source
        if local.is_dir():
            local = local / "index.html"
        if not local.is_file():
            errors.append(f"{source.relative_to(ROOT)}: missing local resource {link}")
        elif target.fragment and local in pages and unquote(target.fragment) not in pages[local].ids:
            errors.append(f"{source.relative_to(ROOT)}: missing target anchor {link}")
if errors:
    raise SystemExit("\n".join(errors))
print("Public documentation consistency checks passed.")

# Opt-in network check: verifies the actual official release file, not just copied text.
parser = argparse.ArgumentParser()
parser.add_argument("--verify-release", action="store_true")
args = parser.parse_args()
if args.verify_release:
    for attempt in range(3):
        try:
            digest = hashlib.sha256()
            with urlopen(Request(APK, headers={"User-Agent": "LIE-CRANE-public-docs-check"}), timeout=60) as response:
                for chunk in iter(lambda: response.read(1024 * 1024), b""):
                    digest.update(chunk)
            break
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)
    if digest.hexdigest() != DIGEST:
        raise SystemExit("Official APK SHA-256 mismatch")
    print("Official APK SHA-256 verified.")
