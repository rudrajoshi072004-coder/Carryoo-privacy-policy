"""Write the public Driver Partner page."""

from __future__ import annotations

import html

import site_chrome

BUSINESS = site_chrome.BUSINESS_EMAIL
SUPPORT = site_chrome.SUPPORT_EMAIL


def _mailto(address: str, subject: str) -> str:
    safe = html.escape(address, quote=True)
    topic = html.escape(subject, quote=True).replace(" ", "%20")
    return f"mailto:{safe}?subject={topic}"


DRIVER_MAIL = _mailto(SUPPORT, "Carryoo driver partner enquiry")
FLEET_MAIL = _mailto(BUSINESS, "Carryoo fleet owner enquiry")


def render_main() -> str:
    support = html.escape(SUPPORT)
    business = html.escape(BUSINESS)
    return f"""
    <section class="drv-hero">
      <div class="drv-wrap">
        <p class="drv-kicker">Drive with Carryoo</p>
        <h1>Carry goods in Nashik.</h1>
        <p class="drv-lede">Register in the driver app, submit the documents it asks for, and go online after approval.</p>
        <div class="site-actions">
          <a class="site-btn site-btn--primary" href="{DRIVER_MAIL}">Email partner support</a>
          <a class="drv-textlink" href="#join">See how joining works</a>
        </div>
      </div>
    </section>

    <section class="drv-section" id="benefits" aria-labelledby="benefits-title">
      <div class="drv-wrap">
        <h2 id="benefits-title">In the partner app</h2>
        <ol class="drv-benefits">
          <li><span>01</span><div><h3>Set your availability</h3><p>Choose when you are online for work.</p></div></li>
          <li><span>02</span><div><h3>Receive booking requests</h3><p>Requests are offered when a job fits your vehicle.</p></div></li>
          <li><span>03</span><div><h3>Follow the trip</h3><p>See the trip details for a booking you accept.</p></div></li>
          <li><span>04</span><div><h3>Review earnings</h3><p>Completed trips appear in your earnings summary.</p></div></li>
          <li><span>05</span><div><h3>Check your wallet</h3><p>See your wallet and the status of payout requests.</p></div></li>
          <li><span>06</span><div><h3>Reach support</h3><p>Write to partner support about a trip or your account.</p></div></li>
        </ol>
      </div>
    </section>

    <section class="drv-section drv-vehicles" id="vehicles" aria-labelledby="vehicles-title">
      <div class="drv-wrap">
        <h2 id="vehicles-title">Vehicles you can register</h2>
        <p class="drv-intro">The partner app confirms the category that matches yours.</p>
        <ul class="drv-vehicle-list">
          <li><strong>Light</strong><span>Two-wheeler, scooty</span></li>
          <li><strong>Small goods</strong><span>Mini three-wheeler, three-wheeler</span></li>
          <li><strong>City goods</strong><span>Four-wheeler, mini tempo</span></li>
          <li><strong>Larger loads</strong><span>Pickup truck, big tempo, truck</span></li>
        </ul>
      </div>
    </section>

    <section class="drv-section" id="join" aria-labelledby="join-title">
      <div class="drv-wrap">
        <h2 id="join-title">How joining works</h2>
        <ol class="drv-steps">
          <li><span>1</span><h3>Create your account</h3><p>Register in the Carryoo driver app.</p></li>
          <li><span>2</span><h3>Add your documents</h3><p>Submit the identity and vehicle papers the app asks for, including your driving licence and vehicle registration.</p></li>
          <li><span>3</span><h3>Wait for review</h3><p>Carryoo reviews the account. Booking requests follow approval.</p></li>
          <li><span>4</span><h3>Go online</h3><p>After approval, go online and accept requests that match your vehicle.</p></li>
        </ol>
      </div>
    </section>

    <section class="drv-section drv-earn" id="earnings" aria-labelledby="earnings-title">
      <div class="drv-wrap drv-earn__grid">
        <h2 id="earnings-title">Earnings and wallet</h2>
        <p>The partner app shows an earnings summary, completed trips, your wallet, and payout status. What you earn follows the trips you complete.</p>
      </div>
    </section>

    <section class="drv-fleet" id="owners" aria-labelledby="owners-title">
      <div class="drv-wrap">
        <p class="drv-kicker">Fleet owners</p>
        <h2 id="owners-title">Run more than one vehicle</h2>
        <p>The owner app is where you add drivers, keep vehicle records, follow trips, and review earnings and settlements for your fleet.</p>
        <div class="site-actions">
          <a class="site-btn site-btn--primary" href="{FLEET_MAIL}">Email the business team</a>
        </div>
      </div>
    </section>

    <section class="drv-section" id="questions" aria-labelledby="questions-title">
      <div class="drv-wrap">
        <h2 id="questions-title">Questions</h2>
        <div class="site-faq drv-faq">
          <details class="site-faq__item">
            <summary>Who can become a driver partner?</summary>
            <p>A person with an eligible vehicle who completes registration and document checks in the Carryoo driver app. Carryoo is working with partners in Nashik.</p>
          </details>
          <details class="site-faq__item">
            <summary>Which vehicles can be registered?</summary>
            <p>Two-wheelers, scooties, mini three-wheelers, three-wheelers, four-wheelers, mini tempos, pickup trucks, big tempos, and trucks. The app confirms the category for your vehicle.</p>
          </details>
          <details class="site-faq__item">
            <summary>What documents are required?</summary>
            <p>The app asks for identity verification, your driving licence, and vehicle registration documents. Extra papers may be requested for your vehicle. Submit them in the app, not by email.</p>
          </details>
          <details class="site-faq__item">
            <summary>How does onboarding work?</summary>
            <p>Create an account, submit the documents the app requests, and wait for approval. Booking requests are offered after the account is approved.</p>
          </details>
          <details class="site-faq__item">
            <summary>How are bookings received?</summary>
            <p>While you are online, the app can offer a booking that fits your vehicle. You choose whether to accept it.</p>
          </details>
          <details class="site-faq__item">
            <summary>Where can earnings be viewed?</summary>
            <p>In the partner app, with your completed trips, wallet, and payout status.</p>
          </details>
          <details class="site-faq__item">
            <summary>How can drivers contact support?</summary>
            <p>Email <a href="mailto:{support}">{support}</a>.</p>
          </details>
          <details class="site-faq__item">
            <summary>Can fleet owners enquire about joining?</summary>
            <p>Yes. Email <a href="mailto:{business}">{business}</a>. The owner app covers drivers, vehicles, trips, and earnings records.</p>
          </details>
        </div>
      </div>
    </section>

    <section class="drv-support" id="support" aria-labelledby="support-title">
      <div class="drv-wrap drv-support__grid">
        <h2 id="support-title">Driver support</h2>
        <div>
          <h3>Drivers</h3>
          <a href="{DRIVER_MAIL}">{support}</a>
        </div>
        <div>
          <h3>Fleet owners</h3>
          <a href="{FLEET_MAIL}">{business}</a>
        </div>
      </div>
    </section>
"""


def render_page(prefix: str = "") -> str:
    css = html.escape(f"{prefix}assets/site/site.css", quote=True)
    page_css = html.escape(f"{prefix}assets/site/driver-partner.css", quote=True)
    script = html.escape(f"{prefix}assets/site/site.js", quote=True)
    icon = site_chrome._favicon_href(prefix)
    header = site_chrome.render_header("driver-partner", prefix)
    footer = site_chrome.render_footer(prefix)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Drive with Carryoo in Nashik. Register in the partner app, complete verification, and go online after approval.">
  <title>Drive with Carryoo</title>
  <link rel="icon" type="image/png" href="{icon}">
  <script>document.documentElement.classList.add("site-js");</script>
  <link rel="stylesheet" href="{css}">
  <link rel="stylesheet" href="{page_css}">
  <script src="{script}" defer></script>
</head>
<body class="site-page site-page--driver drv-page">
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
    page = site_chrome.ROOT / "driver-partner.html"
    page.write_text(render_page(""), encoding="utf-8", newline="\n")
    print(f"Wrote {page}")


if __name__ == "__main__":
    main()
