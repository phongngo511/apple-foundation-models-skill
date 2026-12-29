"""Collect Apple Developer Markdown metadata and public symbol links only."""
import argparse
import difflib
import json
import os
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "skills/apple-foundation-models/references/apple-index.md"
SOURCES = ROOT / "scripts/sources.txt"
BASE = "https://developer.apple.com/documentation/"
PAGE = re.compile(r"(?:foundationmodels|evaluations)(?:/[a-z0-9_.-]+)*")
TARGET = re.compile(r"^\[.*?\]\(/documentation/((?:FoundationModels|Evaluations)/[a-zA-Z0-9_./:()-]+)\)$", re.M)
PLATFORMS = ("iOS", "iPadOS", "macOS", "macCatalyst", "visionOS", "tvOS", "watchOS")


def read_page(path, cache=None):
    if cache is not None:
        return (cache / (path + ".md")).read_text(encoding="utf-8")
    req = Request(BASE + path + ".md", headers={
        "Accept": "text/markdown",
        "User-Agent": "FoundationModelsSkill/1.0 (+https://github.com/phongngo511/apple-foundation-models-skill)"
    })
    for attempt in range(3):
        time.sleep(0.5 if attempt == 0 else 2 ** attempt)
        try:
            with urlopen(req, timeout=25) as response:
                if not response.url.startswith(BASE):
                    raise ValueError("Unexpected documentation redirect")
                body = response.read(2_000_001)
                if len(body) > 2_000_000:
                    raise ValueError("Page too large")
                return body.decode("utf-8")
        except HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise
            if exc.code == 429:
                delay = exc.headers.get("Retry-After", "5")
                if not delay.isdigit() or int(delay) > 60:
                    raise
                time.sleep(int(delay))
        except (TimeoutError, URLError):
            if attempt == 2:
                raise


def parse(path, body):
    header = re.match(r"\s*<!--\s*(\{.*?\})\s*-->", body, re.S)
    if not header:
        raise ValueError("Missing Apple Markdown metadata")
    info = json.loads(header[1])
    if info["identifier"].lower() != "/documentation/" + path:
        raise ValueError("Wrong document")
    if info["documentType"] == "article":
        return None, None, []
    if info["documentType"] != "symbol":
        raise ValueError("Unexpected document type")
    available = {}
    for version in info["availability"]:
        item = re.fullmatch(r"([A-Za-z]+): (\d+(?:\.\d+){0,2}) -", version)
        if not item:
            raise ValueError("Review changed availability format: " + version)
        available[item[1]] = item[2].removesuffix(".0") if item[2].count(".") == 2 else item[2]
    links = sorted({link for link in TARGET.findall(body) if ".." not in link}, key=str.lower)
    if not links:
        raise ValueError("No linked symbols found")
    title = info["title"]
    if not re.fullmatch(r"[A-Za-z0-9. ]+", title):
        raise ValueError("Unexpected symbol name")
    return title, available, links


def render(paths, cache=None):
    table, articles, links = [], [], []
    for path in paths:
        if not PAGE.fullmatch(path) or ".." in path:
            raise ValueError("Invalid source path")
        try:
            name, versions, children = parse(path, read_page(path, cache))
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise ValueError(f"{path}: {exc}") from exc
        if versions is None:
            label = path.split("/")[-1].replace("-", " ")
            articles.append(f"- [{label}]({BASE}{path})")
            continue
        table.append("| [" + name + "](" + BASE + path + ") | " +
                     " | ".join(versions.get(platform, "—") for platform in PLATFORMS) + " |")
        links += ["", "### " + name, ""]
        for child in children:
            # Preserve Apple's spelling while escaping parentheses in link destinations.
            url = child.replace("(", "%28").replace(")", "%29")
            links.append(f"- [`{child}`]({BASE}{url})")
    return "\n".join([
        "# Apple API index", "",
        f"Generated from {len(paths)} Apple Developer pages with `python3 scripts/refresh.py`. "
        "Search for the member name. Follow the link to check overloads and availability. "
        "An em dash means the page lists no introduction for that platform. "
        "Type availability alone cannot establish device eligibility or member availability.", "",
        "## Types and frameworks", "", "| Page | " + " | ".join(PLATFORMS) + " |",
        "| --- " * (1 + len(PLATFORMS)) + "|", *table,
        "", "## Articles", "", *articles, "", "## Related documentation by source page", *links, ""
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Show drift without writing")
    parser.add_argument("--from-dir", type=Path, help="Use a local mirror with paths from sources.txt plus .md")
    args = parser.parse_args()
    paths = SOURCES.read_text().splitlines()
    if not paths or paths != sorted(set(paths)):
        parser.error("Use a sorted, unique, nonempty source list")
    try:
        new = render(paths, args.from_dir)
    except ValueError as exc:
        parser.error(str(exc))
    old = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else ""
    if new == old:
        print(f"No index changes across {len(paths)} sources")
        return 0
    if args.check:
        sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                                  "checked-in", "upstream"))
        return 1
    with NamedTemporaryFile("w", dir=OUTPUT.parent, delete=False, encoding="utf-8") as file:
        file.write(new)
    os.replace(file.name, OUTPUT)
    print(f"Updated {OUTPUT.name} from {len(paths)} sources")
    return 0


if __name__ == "__main__":
    sys.exit(main())
