"""Durable legal content & structure regression validator for Carryoo Privacy Policy.

Validates generated HTML (index.html, privacy-policy.html) against PRIVACY_POLICY.md
and an explicit pinned baseline manifest (independent of moving Git HEAD).

To update the pinned baseline after an intentional, legally approved change to
PRIVACY_POLICY.md, run:
    python validate_legal.py --update-baseline
"""
import argparse
import hashlib
import json
import re
from pathlib import Path
import build_index

BASELINE_FILE = Path("legal_baseline.json")


def strip_tags(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def extract_table_cells(html_fragment: str) -> list:
    tables = []
    for tbl in re.findall(r"<table>(.*?)</table>", html_fragment, re.DOTALL):
        rows = []
        for tr in re.findall(r"<tr>(.*?)</tr>", tbl, re.DOTALL):
            cells = [strip_tags(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.DOTALL)]
            rows.append(cells)
        tables.append(rows)
    return tables


def compute_manifest_from_markdown() -> dict:
    md_text = Path("PRIVACY_POLICY.md").read_text(encoding="utf-8")
    body_html = build_index.body
    h2_list = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body_html, re.DOTALL)
    h3_list = re.findall(r'<h3 class="subsection-title">(.*?)</h3>', body_html, re.DOTALL)
    tables = extract_table_cells(body_html)
    links = re.findall(r'href="([^"]+)"', body_html)
    return {
        "markdown_sha256": sha256_text(md_text.replace("\r\n", "\n")),
        "h2_headings": [[hid, strip_tags(title)] for hid, title in h2_list],
        "h3_count": len(h3_list),
        "table_count": len(tables),
        "tables_sha256": sha256_text(json.dumps(tables, ensure_ascii=False)),
        "paragraph_count": body_html.count("<p>"),
        "list_item_count": body_html.count("<li>"),
        "info_box_count": body_html.count('<div class="info-box">'),
        "links": links,
        "plain_text_sha256": sha256_text(strip_tags(body_html)),
    }


def validate_html_file(target_path: Path, manifest: dict) -> None:
    html = target_path.read_text(encoding="utf-8")

    # 1. Extract article body
    art_match = re.search(r'<article class="legal-content"[^>]*>(.*?)</article>', html, re.DOTALL)
    assert art_match, f"{target_path}: Missing <article class='legal-content'>"
    curr_art = art_match.group(1).strip()

    # 2. Primary headings & IDs
    curr_h2 = [
        [hid, strip_tags(title)]
        for hid, title in re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', curr_art, re.DOTALL)
    ]
    assert curr_h2 == manifest["h2_headings"], f"{target_path}: H2 headings/IDs mismatch"

    # 3. Subsection headings
    curr_h3_count = len(re.findall(r'<h3 class="subsection-title">(.*?)</h3>', curr_art, re.DOTALL))
    assert curr_h3_count == manifest["h3_count"], f"{target_path}: H3 count mismatch"

    # 4. Duplicate IDs & required anchors
    all_ids = re.findall(r'\bid="([^"]+)"', html)
    dups = [x for x in set(all_ids) if all_ids.count(x) > 1]
    assert not dups, f"{target_path}: Duplicate IDs found: {dups}"
    assert "account-deletion" in all_ids, f"{target_path}: Missing #account-deletion"
    assert "grievance-officer-and-contact" in all_ids, f"{target_path}: Missing #grievance-officer-and-contact"

    # 5. Internal anchor resolution (TOC + in-body)
    id_set = set(all_ids)
    anchors = re.findall(r'href="#([^"]+)"', html)
    broken = [a for a in anchors if a not in id_set]
    assert not broken, f"{target_path}: Broken internal anchors: {broken}"

    # 6. Structural counts
    assert curr_art.count("<table>") == manifest["table_count"], f"{target_path}: Table count mismatch"
    assert curr_art.count('<div class="table-wrap"') == manifest["table_count"], f"{target_path}: Table wrapper count mismatch"
    assert curr_art.count('<div class="info-box">') == manifest["info_box_count"], f"{target_path}: Info box count mismatch"
    assert curr_art.count("<p>") == manifest["paragraph_count"], f"{target_path}: Paragraph count mismatch"
    assert curr_art.count("<li>") == manifest["list_item_count"], f"{target_path}: List item count mismatch"

    # 7. Table cell contents & ordering
    curr_tables = extract_table_cells(curr_art)
    assert sha256_text(json.dumps(curr_tables, ensure_ascii=False)) == manifest["tables_sha256"], (
        f"{target_path}: Table cell contents or ordering changed!"
    )

    # 8. Hyperlinks & plain-text parity
    curr_links = re.findall(r'href="([^"]+)"', curr_art)
    assert curr_links == manifest["links"], f"{target_path}: Legal hyperlinks changed!"
    assert sha256_text(strip_tags(curr_art)) == manifest["plain_text_sha256"], (
        f"{target_path}: Legal body plain text differs from manifest!"
    )

    # 9. Accessibility & layout landmarks
    assert 'href="assets/legal/legal.css"' in html
    assert 'src="assets/legal/legal.js"' in html
    assert '<main id="main-content"' in html
    assert html.count("<h1") == 1


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate Carryoo legal HTML against pinned Markdown manifest.")
    parser.add_argument("--update-baseline", action="store_true", help="Write/refresh legal_baseline.json from current PRIVACY_POLICY.md.")
    args = parser.parse_args()

    current_manifest = compute_manifest_from_markdown()

    if args.update_baseline:
        BASELINE_FILE.write_text(json.dumps(current_manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Updated {BASELINE_FILE} (markdown_sha256={current_manifest['markdown_sha256'][:12]}...)")
        return

    assert BASELINE_FILE.exists(), f"Missing {BASELINE_FILE}. Run with --update-baseline to initialize."
    pinned = json.loads(BASELINE_FILE.read_text(encoding="utf-8"))
    assert current_manifest == pinned, (
        "PRIVACY_POLICY.md or parsed legal structure differs from pinned legal_baseline.json! "
        "If this legal update is intentional and approved, run: python validate_legal.py --update-baseline"
    )

    index_path = Path("index.html")
    privacy_path = Path("privacy-policy.html")
    validate_html_file(index_path, pinned)
    validate_html_file(privacy_path, pinned)
    assert index_path.read_text(encoding="utf-8") == privacy_path.read_text(encoding="utf-8"), (
        "index.html and privacy-policy.html are not identical!"
    )

    # Determinism check
    cfg = build_index.LegalPageConfig(
        title="Privacy Policy",
        description=build_index.PRIVACY_POLICY_DESCRIPTION,
        source_md=Path("PRIVACY_POLICY.md"),
        output_paths=[index_path, privacy_path],
        active_nav="privacy-policy",
        robots="index, follow",
        canonical_url="https://www.carryoo.in/privacy-policy",
        breadcrumbs=[("Carryoo", None), ("Privacy Policy", None)],
    )
    out1 = build_index.render_legal_page(cfg, build_index.body, build_index.md)
    out2 = build_index.render_legal_page(cfg, build_index.body, build_index.md)
    assert out1 == out2, "Generator output is not deterministic!"
    assert out1 == index_path.read_text(encoding="utf-8"), "Generated output differs from index.html!"

    print(
        "REGRESSION_VALIDATION_PASSED:",
        f"h2={len(pinned['h2_headings'])}",
        f"h3={pinned['h3_count']}",
        f"tables={pinned['table_count']}",
        f"p={pinned['paragraph_count']}",
        f"li={pinned['list_item_count']}",
        "tables_sha256=OK",
        "plain_text_sha256=OK",
        "deterministic=True",
    )


if __name__ == "__main__":
    main()
