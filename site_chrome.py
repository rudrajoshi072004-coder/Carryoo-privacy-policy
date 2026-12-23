"""Shared Carryoo header, footer, and preview generator.

build_index.py calls render_header() and render_footer(). Preview HTML is
written outside this directory, so the production file server does not need
a special route for it.
"""

from __future__ import annotations

import html
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREVIEWS = ROOT.parent / "_carryoo-previews"
PREVIEW_ASSET_PREFIX = "../Carryoo-privacy-policy/"

NAV = (
    ("enterprise", "For Enterprise", "enterprise.html"),
    ("driver-partner", "Driver Partner", "driver-partner.html"),
    ("support", "Support", "support.html"),
    ("privacy-policy", "Privacy Policy", "privacy-policy.html"),
)

SUPPORT_EMAIL = "support@nashikflow.app"
BUSINESS_EMAIL = "business@nashikflow.app"
ENTITY_LINE = (
    "© 2026 Carryoo / [Legal Entity Name]. "
    "[Registered Office Address, Nashik, Maharashtra, India]"
)


def _page_href(root_prefix: str, href: str) -> str:
    return f"{root_prefix}{href}"


def _logo_src(root_prefix: str) -> str:
    mark = ROOT / "assets" / "site" / "carryoo-mark.png"
    relative = "assets/site/carryoo-mark.png" if mark.exists() else "assets/carryoo-logo.png"
    return html.escape(f"{root_prefix}{relative}", quote=True)


def _favicon_href(root_prefix: str) -> str:
    favicon = ROOT / "assets" / "site" / "favicon.png"
    relative = "assets/site/favicon.png" if favicon.exists() else "assets/carryoo-logo.png"
    return html.escape(f"{root_prefix}{relative}", quote=True)


def _is_current(key: str, active: str) -> bool:
    if key == active:
        return True
    return key == "privacy-policy" and active in {"privacy-policy", "index"}


def render_brand(root_prefix: str, href: str) -> str:
    safe_href = html.escape(href, quote=True)
    return (
        f'<a class="site-brand" href="{safe_href}">'
        f'<img class="site-brand__mark" src="{_logo_src(root_prefix)}" alt="" width="40" height="40">'
        f'<span class="site-brand__name">Carryoo</span>'
        f"</a>"
    )


def render_nav_items(active: str, root_prefix: str) -> str:
    items = []
    for key, label, href in NAV:
        current = _is_current(key, active)
        classes = "site-nav__link is-active" if current else "site-nav__link"
        aria = ' aria-current="page"' if current else ""
        url = html.escape(_page_href(root_prefix, href), quote=True)
        items.append(
            f'<li><a class="{classes}" href="{url}"{aria}>{html.escape(label)}</a></li>'
        )
    return "".join(items)


def render_header(active: str, root_prefix: str = "", menu_open: bool = False) -> str:
    expanded = "true" if menu_open else "false"
    open_class = " is-open" if menu_open else ""
    initial = ' data-site-nav-initial="open"' if menu_open else ""
    home = html.escape(_page_href(root_prefix, "index.html"), quote=True)
    return f"""<header class="site-header">
  <div class="site-header__inner">
    {render_brand(root_prefix, home)}
    <button class="site-nav__toggle" type="button" data-site-nav-toggle aria-expanded="{expanded}" aria-controls="site-nav"{initial}>
      <span data-site-nav-label>{"Close" if menu_open else "Menu"}</span>
    </button>
    <nav id="site-nav" class="site-nav{open_class}" data-site-nav-panel aria-label="Primary">
      <ul class="site-nav__list">
        {render_nav_items(active, root_prefix)}
      </ul>
    </nav>
  </div>
</header>"""


def render_footer(root_prefix: str = "", legal_base: str | None = None) -> str:
    base = f"{root_prefix}privacy-policy.html" if legal_base is None else legal_base
    deletion = html.escape(f"{base}#account-deletion", quote=True)
    grievance = html.escape(f"{base}#grievance-officer-and-contact", quote=True)
    home = html.escape(_page_href(root_prefix, "index.html"), quote=True)
    links = []
    for _key, label, href in NAV:
        url = html.escape(_page_href(root_prefix, href), quote=True)
        links.append(f'<li><a href="{url}">{html.escape(label)}</a></li>')
    links.append(f'<li><a href="{deletion}">Account Deletion</a></li>')
    links.append(f'<li><a href="{grievance}">Grievance Officer</a></li>')
    support = html.escape(SUPPORT_EMAIL)
    business = html.escape(BUSINESS_EMAIL)
    return f"""<footer class="site-footer">
  <div class="site-footer__inner">
    {render_brand(root_prefix, home)}
    <ul class="site-footer__nav">
      {"".join(links)}
    </ul>
    <p class="site-footer__contact">
      <a href="mailto:{support}">{support}</a>
      <a href="mailto:{business}">{business}</a>
    </p>
    <p class="site-footer__meta">{html.escape(ENTITY_LINE)}</p>
  </div>
</footer>"""


def render_document(
    *,
    title: str,
    active: str,
    main: str,
    variant: str,
    root_prefix: str = PREVIEW_ASSET_PREFIX,
    menu_open: bool = False,
    legal_base: str | None = None,
) -> str:
    safe_title = html.escape(title)
    css = html.escape(f"{root_prefix}assets/site/site.css", quote=True)
    script = html.escape(f"{root_prefix}assets/site/site.js", quote=True)
    icon = _favicon_href(root_prefix)
    header = render_header(active, root_prefix, menu_open=menu_open)
    footer = render_footer(root_prefix, legal_base=legal_base)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="noindex, nofollow">
  <title>{safe_title}</title>
  <link rel="icon" type="image/png" href="{icon}">
  <script>document.documentElement.classList.add("site-js");</script>
  <link rel="stylesheet" href="{css}">
  <script src="{script}" defer></script>
</head>
<body class="site-page site-page--{html.escape(variant, quote=True)}">
  <a class="site-skip" href="#main">Skip to main content</a>
{header}
  <main id="main" class="site-container">
    <p class="site-preview-banner">Layout preview only. Text on this page is illustrative and is not approved Carryoo business information.</p>
{main}
  </main>
{footer}
</body>
</html>
"""


def _optimize_logo() -> None:
    src = ROOT / "assets" / "carryoo-logo.png"
    if not src.exists():
        raise SystemExit(f"Missing original logo: {src}")
    site = ROOT / "assets" / "site"
    site.mkdir(parents=True, exist_ok=True)
    mark = site / "carryoo-mark.png"
    favicon = site / "favicon.png"
    report = Path(r"D:\DevCache\Temp\carryoo-w2-assets.txt")
    script = f"""
Add-Type -AssemblyName System.Drawing
$srcPath = '{src}'
$img = [System.Drawing.Image]::FromFile($srcPath)
$width = $img.Width
$height = $img.Height
function Save-Sized([int]$size, [string]$dest) {{
  $bmp = New-Object System.Drawing.Bitmap $size, $size
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
  $g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
  $g.Clear([System.Drawing.Color]::Transparent)
  $g.DrawImage($img, 0, 0, $size, $size)
  $g.Dispose()
  $bmp.Save($dest, [System.Drawing.Imaging.ImageFormat]::Png)
  $bmp.Dispose()
}}
Save-Sized 192 '{mark}'
Save-Sized 64 '{favicon}'
$img.Dispose()
$srcLen = (Get-Item -LiteralPath $srcPath).Length
$markLen = (Get-Item -LiteralPath '{mark}').Length
$favLen = (Get-Item -LiteralPath '{favicon}').Length
Set-Content -LiteralPath '{report}' -Encoding utf8 -Value @(
  "original_bytes=$srcLen",
  "original_px=${{width}}x${{height}}",
  "mark_bytes=$markLen",
  "mark_px=192x192",
  "favicon_bytes=$favLen",
  "favicon_px=64x64"
)
"""
    completed = subprocess.run(
        ["powershell", "-NoProfile", "-Command", script],
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0 or not mark.exists() or not favicon.exists():
        detail = (completed.stderr or completed.stdout or "").strip()
        raise SystemExit(f"Logo derivative was not written. {detail}")


HEADER_FOOTER_MAIN = """
    <section class="site-section">
      <h1 class="site-title-marketing">Shared header and footer</h1>
      <p class="site-lede">This preview shows the corporate header and footer on an otherwise empty page. It is not a public Carryoo page.</p>
    </section>
"""

MARKETING_MAIN = """
    <section class="site-section">
      <h1 class="site-title-marketing">Sample logistics headline</h1>
      <p class="site-lede">This sentence exists so type size, line length, and the space under a headline can be judged. It does not describe a Carryoo service.</p>
      <div class="site-actions">
        <a class="site-btn site-btn--primary" href="#sample-section">Primary action</a>
        <a class="site-btn site-btn--secondary" href="#sample-section">Secondary action</a>
      </div>
    </section>
    <hr class="site-rule">
    <section class="site-section" id="sample-section">
      <h2 class="site-heading">Sample section</h2>
      <div class="site-stack" style="margin-top:24px">
        <p>Section text stays in a readable measure and lines up with the header. No statistic, city, or customer is stated here.</p>
        <a class="site-text-link" href="../support.html">Text link to an existing page</a>
      </div>
      <dl class="site-rows" style="margin-top:32px">
        <div><dt>Row label</dt><dd>Illustrative row value for spacing only.</dd></div>
        <div><dt>Second row</dt><dd>Another non-factual line used to check alignment.</dd></div>
      </dl>
      <figure class="site-figure" style="margin-top:40px;max-width:640px">
        <div style="min-height:180px"></div>
        <figcaption>Photograph placeholder. No image is used until a real photograph is approved.</figcaption>
      </figure>
    </section>
"""

LEGAL_MAIN = """
    <header class="site-section" style="padding-bottom:32px">
      <h1 class="site-title-legal">Sample document title</h1>
      <p class="site-lede">A sample opening sentence for a legal page. This is not the Carryoo Privacy Policy, and it does not change any published section.</p>
      <p class="site-muted" style="margin-top:12px">Sample dates are omitted so this preview cannot be confused with the published policy.</p>
    </header>
    <div class="site-legal-layout">
      <nav aria-label="Sample document index">
        <ol class="site-legal-index">
          <li><a href="#sample-a" aria-current="true">Sample section A</a></li>
          <li><a href="#sample-b">Sample section B</a></li>
        </ol>
      </nav>
      <article class="site-measure">
        <h2 class="site-heading" id="sample-a">Sample section A</h2>
        <p style="margin-top:16px">This paragraph is set to the legal reading measure of about seventy-two characters. It is filler for typography review and must not be published as policy text.</p>
        <h2 class="site-heading" id="sample-b" style="margin-top:40px">Sample section B</h2>
        <p style="margin-top:16px">A second sample paragraph checks the space between document headings without copying the privacy policy.</p>
      </article>
    </div>
"""

SUPPORT_MAIN = """
    <section class="site-support">
      <header class="site-section" style="padding-bottom:8px">
        <h1 class="site-title-legal">Sample help heading</h1>
        <p class="site-lede">This block shows support components only. It does not replace the Support page and it does not add a search box or a contact form.</p>
      </header>
      <div class="site-actions">
        <a class="site-btn site-btn--primary" href="mailto:support@nashikflow.app">Email support</a>
        <a class="site-btn site-btn--secondary" href="mailto:business@nashikflow.app">Email business</a>
      </div>
      <h2 class="site-heading" style="margin-top:48px">Sample topics</h2>
      <dl class="site-rows" style="margin-top:8px">
        <div><dt>Bookings</dt><dd>Illustrative topic row. Not an instruction for a live booking.</dd></div>
        <div><dt>Account</dt><dd>Illustrative topic row. The published deletion steps stay on the privacy policy.</dd></div>
      </dl>
      <h2 class="site-heading" style="margin-top:48px">Sample questions</h2>
      <div class="site-faq" style="margin-top:8px">
        <details class="site-faq__item">
          <summary>Sample question one</summary>
          <p>Sample answer used to check the disclosure control. It is not a Carryoo FAQ.</p>
        </details>
        <details class="site-faq__item">
          <summary>Sample question two</summary>
          <p>Second sample answer. No refund time or payout amount is stated.</p>
        </details>
      </div>
    </section>
"""


def write_previews() -> None:
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    pages = (
        (
            "header-footer.html",
            render_document(
                title="Preview: Header and footer | Carryoo",
                active="",
                variant="marketing",
                main=HEADER_FOOTER_MAIN,
            ),
        ),
        (
            "mobile-menu-closed.html",
            render_document(
                title="Preview: Mobile menu closed | Carryoo",
                active="",
                variant="marketing",
                main=HEADER_FOOTER_MAIN,
                menu_open=False,
            ),
        ),
        (
            "mobile-menu-open.html",
            render_document(
                title="Preview: Mobile menu open | Carryoo",
                active="",
                variant="marketing",
                main=HEADER_FOOTER_MAIN,
                menu_open=True,
            ),
        ),
        (
            "marketing-type.html",
            render_document(
                title="Preview: Marketing type | Carryoo",
                active="enterprise",
                variant="marketing",
                main=MARKETING_MAIN,
            ),
        ),
        (
            "legal-type.html",
            render_document(
                title="Preview: Legal type | Carryoo",
                active="privacy-policy",
                variant="legal",
                main=LEGAL_MAIN,
            ),
        ),
        (
            "support-components.html",
            render_document(
                title="Preview: Support components | Carryoo",
                active="support",
                variant="support",
                main=SUPPORT_MAIN,
            ),
        ),
    )
    for name, document in pages:
        path = PREVIEWS / name
        path.write_text(document, encoding="utf-8", newline="\n")
        print(f"Wrote {path}")


def main() -> None:
    _optimize_logo()
    write_previews()


if __name__ == "__main__":
    main()
