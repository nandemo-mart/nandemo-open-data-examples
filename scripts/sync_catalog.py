"""Refresh the generated section of the README from the public catalog."""

import argparse
import json
import re
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen


ORIGIN = "https://nandemo-collector.mp-hayashi0507.workers.dev"
CATALOG = f"{ORIGIN}/market/samples.json?via=check"
BEGIN = "<!-- BEGIN NANDEMO PUBLIC CATALOG -->"
END = "<!-- END NANDEMO PUBLIC CATALOG -->"
PRODUCT_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")
TABLE_MARKUP = re.compile(r"[&<>|\\`*_\[\]~:@]")


def table_text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("An item is missing its title or category")
    return TABLE_MARKUP.sub(lambda match: f"&#{ord(match.group())};", " ".join(value.split()))


def render_catalog(catalog):
    if (not isinstance(catalog, dict) or catalog.get("service") != "NANDEMO MARKET"
            or catalog.get("mode") != "free_samples" or catalog.get("payment") != "none"
            or not isinstance(catalog.get("items"), list)):
        raise ValueError("Expected the public free-product catalog")

    items = catalog["items"]
    if not items:
        return "現在公開中の無料商品はありません。"

    lines = [
        f"無料商品 {len(items)}件。NANDEMOで公開された商品を掲載します。",
        "",
        "| 分野 | 商品 | CSV |",
        "| --- | --- | --- |",
    ]
    seen = set()
    for item in reversed(items):
        slug = item.get("id") if isinstance(item, dict) else None
        if (not isinstance(slug, str) or not PRODUCT_ID.fullmatch(slug)
                or slug in seen or type(item.get("price")) is not int or item["price"] != 0):
            raise ValueError("Unexpected ID or price in the public catalog")
        seen.add(slug)
        title = table_text(item.get("title"))
        category = table_text(item.get("category"))
        product = f"{ORIGIN}/market/samples/{slug}?via=github"
        csv = f"{ORIGIN}/api/market/samples/{slug}.csv?via=github"
        lines.append(f"| {category} | [{title}]({product}) | [CSVを取得]({csv}) |")
    return "\n".join(lines)


def refresh_readme(path, catalog):
    original = path.read_text(encoding="utf-8")
    if original.count(BEGIN) != 1 or original.count(END) != 1:
        raise ValueError("Expected one generated catalog section")
    before, _, middle = original.partition(BEGIN)
    if END not in middle:
        raise ValueError("Unexpected catalog section markers")
    _, _, after = middle.partition(END)
    updated = before + BEGIN + "\n\n" + render_catalog(catalog) + "\n\n" + END + after
    if updated != original:
        path.write_text(updated, encoding="utf-8")
    return updated != original


def download_catalog():
    limit = 4 * 1024 * 1024
    request = Request(CATALOG, headers={"User-Agent": "NANDEMO-README-Sync/1.0", "Accept": "application/json"})
    with urlopen(request, timeout=20) as response:
        if response.geturl() != CATALOG or response.headers.get_content_type() != "application/json":
            raise ValueError("Unexpected public catalog response")
        body = response.read(limit + 1)
    if len(body) > limit:
        raise ValueError("The catalog response is too large")
    return json.loads(body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--readme", type=Path, default=Path("README.md"))
    parser.add_argument("--catalog", type=Path, help="Use a local fixture instead of the public endpoint")
    args = parser.parse_args()
    try:
        catalog = json.loads(args.catalog.read_bytes()) if args.catalog else download_catalog()
        print("Updated README.md" if refresh_readme(args.readme, catalog) else "README.md is up to date")
    except (OSError, URLError, ValueError) as error:
        parser.exit(1, f"NANDEMO catalog sync: {error}\n")


if __name__ == "__main__":
    main()
