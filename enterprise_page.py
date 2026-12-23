"""Write the public Enterprise page. Does not create a second public URL."""

from __future__ import annotations

import html

import site_chrome

BUSINESS = site_chrome.BUSINESS_EMAIL
SUPPORT = site_chrome.SUPPORT_EMAIL
MAILTO = (
    f"mailto:{BUSINESS}?subject="
    + html.escape("Carryoo business enquiry", quote=True).replace(" ", "%20")
)


def render_main() -> str:
    business = html.escape(BUSINESS)
    support = html.escape(SUPPORT)
    return f"""
    <section class="ent-hero">
      <div class="ent-wrap">
        <p class="ent-kicker">Carryoo for Business</p>
        <h1>Move goods.<br>Move business forward.</h1>
        <p class="ent-lede">Goods transport for businesses in Nashik. Tell us the pickup, the drop, and what you are moving.</p>
        <div class="site-actions">
          <a class="site-btn site-btn--primary" href="{MAILTO}">Email the business team</a>
        </div>
        <ul class="ent-hero__groups" aria-label="Vehicle groups">
          <li>Light</li>
          <li>Small goods</li>
          <li>City goods</li>
          <li>Larger loads</li>
        </ul>
      </div>
    </section>

    <section class="ent-section ent-uses" id="uses" aria-labelledby="uses-title">
      <div class="ent-wrap">
        <header class="ent-head">
          <h2 id="uses-title">Logistics for your business</h2>
          <p class="ent-intro">Local transport for shops, sellers, distributors, and manufacturers.</p>
        </header>
        <div class="ent-uses__grid">
          <div>
            <h3>Retail and wholesale</h3>
            <p>Shop restocks and wholesale transfers across Nashik.</p>
          </div>
          <div>
            <h3>E-commerce and FMCG</h3>
            <p>Parcels and cases for sellers and distributors. The vehicle is agreed before you ship.</p>
          </div>
          <div>
            <h3>Manufacturing and construction</h3>
            <p>Finished goods and building materials that fit the vehicle. Hazardous and oversized loads are not carried.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="ent-section ent-vehicles" id="vehicles" aria-labelledby="vehicles-title">
      <div class="ent-wrap">
        <header class="ent-head">
          <h2 id="vehicles-title">Find the right vehicle</h2>
          <p class="ent-intro">Four groups, from a two-wheeler to a truck. Size and price are confirmed with the booking.</p>
        </header>
        <ul class="ent-catalogue">
          <li><strong>Light</strong><span>Two-wheeler, scooty</span></li>
          <li><strong>Small goods</strong><span>Mini three-wheeler, three-wheeler</span></li>
          <li><strong>City goods</strong><span>Four-wheeler, mini tempo</span></li>
          <li><strong>Larger loads</strong><span>Pickup truck, big tempo, truck</span></li>
        </ul>
      </div>
    </section>

    <section class="ent-section ent-manage" id="capabilities" aria-labelledby="capabilities-title">
      <div class="ent-wrap">
        <header class="ent-head">
          <h2 id="capabilities-title">Manage your deliveries</h2>
        </header>
        <div class="ent-points">
          <div>
            <h3>Book the vehicle</h3>
            <p>Request a vehicle and keep the pickup and drop on that booking.</p>
          </div>
          <div>
            <h3>Follow the trip</h3>
            <p>Trip status stays on the booking.</p>
          </div>
          <div>
            <h3>Pay and invoice</h3>
            <p>Pay on the booking, save GST details, and request a GST invoice.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="ent-section ent-start" id="start" aria-labelledby="start-title">
      <div class="ent-wrap">
        <header class="ent-head">
          <h2 id="start-title">Getting started</h2>
        </header>
        <ol class="ent-steps">
          <li><span>1</span><h3>Contact us</h3><p>Email the business team.</p></li>
          <li><span>2</span><h3>Share the work</h3><p>Goods, how often, and the Nashik pickup and drop.</p></li>
          <li><span>3</span><h3>Confirm the booking</h3><p>We confirm the vehicle and the booking.</p></li>
        </ol>
      </div>
    </section>

    <section class="ent-contact" id="contact" aria-labelledby="contact-title">
      <div class="ent-wrap">
        <h2 id="contact-title">Let's discuss your requirements</h2>
        <p class="ent-lede">Business arrangements come to this team. Help with a booked trip goes to <a href="mailto:{support}">{support}</a>.</p>
        <a class="ent-mail" href="{MAILTO}">{business}</a>
        <div class="site-actions">
          <a class="site-btn site-btn--primary" href="{MAILTO}">Email the business team</a>
        </div>
      </div>
    </section>

    <section class="ent-section ent-questions" id="questions" aria-labelledby="questions-title">
      <div class="ent-wrap">
        <header class="ent-head">
          <h2 id="questions-title">Questions</h2>
        </header>
        <div class="site-faq ent-faq">
          <details class="site-faq__item">
            <summary>What is Carryoo for Business?</summary>
            <p>Goods transport for businesses in Nashik. The vehicle is confirmed with the booking.</p>
          </details>
          <details class="site-faq__item">
            <summary>Which vehicles can be booked?</summary>
            <p>Two-wheelers, scooties, three-wheelers, four-wheelers, tempos, pickups, and trucks. The vehicle is confirmed when you book.</p>
          </details>
          <details class="site-faq__item">
            <summary>Which cities are included?</summary>
            <p>Nashik.</p>
          </details>
          <details class="site-faq__item">
            <summary>Can I get a GST invoice?</summary>
            <p>Yes. Save GST details on the account and request a GST invoice on a booking.</p>
          </details>
          <details class="site-faq__item">
            <summary>Is there a company dashboard?</summary>
            <p>No. Trip details stay on each booking.</p>
          </details>
          <details class="site-faq__item">
            <summary>How do we start?</summary>
            <p>Email {business}. The team confirms what can be arranged.</p>
          </details>
        </div>
      </div>
    </section>
"""


def render_page(prefix: str = "") -> str:
    css = html.escape(f"{prefix}assets/site/site.css", quote=True)
    page_css = html.escape(f"{prefix}assets/site/enterprise.css", quote=True)
    script = html.escape(f"{prefix}assets/site/site.js", quote=True)
    icon = site_chrome._favicon_href(prefix)
    header = site_chrome.render_header("enterprise", prefix)
    footer = site_chrome.render_footer(prefix)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Carryoo for businesses in Nashik. Discuss goods transport, then confirm the vehicle and the booking.">
  <title>Carryoo for Business</title>
  <link rel="icon" type="image/png" href="{icon}">
  <script>document.documentElement.classList.add("site-js");</script>
  <link rel="stylesheet" href="{css}">
  <link rel="stylesheet" href="{page_css}">
  <script src="{script}" defer></script>
</head>
<body class="site-page site-page--enterprise ent-page">
  <a class="site-skip" href="#main">Skip to main content</a>
{header}
  <main id="main">
{render_main()}
  </main>
{footer}
</body>
</html>
"""


def main() -> None:
    page = site_chrome.ROOT / "enterprise.html"
    page.write_text(render_page(""), encoding="utf-8", newline="\n")
    print(f"Wrote {page}")


if __name__ == "__main__":
    main()
