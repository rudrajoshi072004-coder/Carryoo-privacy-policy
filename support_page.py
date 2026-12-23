"""Write the public Support page."""

from __future__ import annotations

import html

import site_chrome

SUPPORT = site_chrome.SUPPORT_EMAIL
BUSINESS = site_chrome.BUSINESS_EMAIL


def _mailto(address: str, subject: str) -> str:
    safe = html.escape(address, quote=True)
    topic = html.escape(subject, quote=True).replace(" ", "%20")
    return f"mailto:{safe}?subject={topic}"


def render_main() -> str:
    support = html.escape(SUPPORT)
    business = html.escape(BUSINESS)
    customer = _mailto(SUPPORT, "Carryoo customer support")
    driver = _mailto(SUPPORT, "Carryoo driver partner support")
    fleet = _mailto(BUSINESS, "Carryoo fleet owner enquiry")
    return f"""
    <section class="sup-hero">
      <div class="sup-wrap">
        <h1>How can we help?</h1>
        <p class="sup-lede">Write to the address that matches your question. Include your registered mobile number and, for a trip, the booking reference.</p>
        <form class="sup-search" id="helpSearchForm" role="search" action="#faqs" onsubmit="return false;">
          <label class="sup-search__label" for="helpSearch">Search help topics</label>
          <input id="helpSearch" type="search" placeholder="Bookings, payments, account" autocomplete="off">
        </form>
      </div>
    </section>

    <section class="sup-section" id="channels" aria-labelledby="channels-title">
      <div class="sup-wrap">
        <h2 id="channels-title">Who to write to</h2>
        <div class="sup-channels">
          <div>
            <h3>Customer support</h3>
            <p>Bookings, trip status, cancellations, and the customer account.</p>
            <a href="{customer}">{support}</a>
          </div>
          <div>
            <h3>Driver support</h3>
            <p>Registration, documents, trips, the wallet, and payout status.</p>
            <a href="{driver}">{support}</a>
          </div>
          <div>
            <h3>Fleet owner support</h3>
            <p>More than one vehicle, driver records, and fleet earnings.</p>
            <a href="{fleet}">{business}</a>
          </div>
        </div>
      </div>
    </section>

    <section class="sup-section sup-topics" id="topics" aria-labelledby="topics-title">
      <div class="sup-wrap">
        <h2 id="topics-title">Common topics</h2>
        <div class="sup-topics__grid">
          <div id="bookings">
            <h3>Bookings and cancellations</h3>
            <p>Open the booking in the app to see its status. To cancel or ask about a refund, email {support} with the booking reference.</p>
          </div>
          <div id="payments">
            <h3>Payments and refunds</h3>
            <p>You pay on the booking. If a refund applies, support confirms it against that booking. Business customers can save GST details and request a GST invoice.</p>
          </div>
          <div id="privacy">
            <h3>Privacy and account deletion</h3>
            <p>Read the <a href="privacy-policy.html">Privacy Policy</a> or follow the <a href="privacy-policy.html#account-deletion">account deletion</a> steps. The grievance officer is listed in the policy.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="sup-section" id="faqs" aria-labelledby="faqs-title">
      <div class="sup-wrap">
        <h2 id="faqs-title">Frequently asked questions</h2>
        <div class="sup-filters" role="group" aria-label="FAQ categories">
          <button type="button" class="is-active" data-filter="all" aria-pressed="true">All</button>
          <button type="button" data-filter="booking" aria-pressed="false">Bookings</button>
          <button type="button" data-filter="payment" aria-pressed="false">Payments</button>
          <button type="button" data-filter="partner" aria-pressed="false">Driver partner</button>
          <button type="button" data-filter="account" aria-pressed="false">Account</button>
          <button type="button" data-filter="business" aria-pressed="false">Business</button>
        </div>
        <div class="site-faq" id="faqList">
          <details class="site-faq__item" data-tags="booking">
            <summary>How do I see a booking?</summary>
            <p>Open the Carryoo app and select the booking. Trip details stay with that booking. For help, email {support} with your registered mobile number and the booking reference.</p>
          </details>
          <details class="site-faq__item" data-tags="booking payment">
            <summary>How do cancellations and refunds work?</summary>
            <p>Email {support} with the booking reference. Whether a refund applies depends on that booking.</p>
          </details>
          <details class="site-faq__item" data-tags="payment">
            <summary>How do I pay?</summary>
            <p>You pay on the booking. For a payment question, email {support}.</p>
          </details>
          <details class="site-faq__item" data-tags="payment business">
            <summary>Can I get a GST invoice?</summary>
            <p>Yes. Save GST details on the account and request a GST invoice on a booking.</p>
          </details>
          <details class="site-faq__item" data-tags="partner">
            <summary>How do I join as a driver partner?</summary>
            <p>Register in the Carryoo driver app and submit the documents the app asks for. Booking requests follow approval. See <a href="driver-partner.html">Driver Partner</a>.</p>
          </details>
          <details class="site-faq__item" data-tags="partner payment">
            <summary>Where do drivers see earnings?</summary>
            <p>In the partner app, with completed trips, the wallet, and payout status. For a payout question, email {support}.</p>
          </details>
          <details class="site-faq__item" data-tags="account">
            <summary>How do I delete my account?</summary>
            <p>Follow <a href="privacy-policy.html#account-deletion">Account deletion</a>, or email {support} from your registered contact.</p>
          </details>
          <details class="site-faq__item" data-tags="account">
            <summary>I cannot sign in</summary>
            <p>Email {support} with your registered mobile number.</p>
          </details>
          <details class="site-faq__item" data-tags="business">
            <summary>How does a business start?</summary>
            <p>Email {business}. Carryoo confirms the vehicle and the booking. There is no separate company dashboard. See <a href="enterprise.html">Carryoo for Business</a>.</p>
          </details>
          <details class="site-faq__item" data-tags="business partner">
            <summary>Can a fleet owner enquire?</summary>
            <p>Yes. Email {business}. The owner app covers drivers, vehicles, trips, and earnings records.</p>
          </details>
        </div>
        <p class="sup-empty" id="faqEmpty" hidden>No topics matched. Email {support}.</p>
      </div>
    </section>
"""


def render_page(prefix: str = "") -> str:
    css = html.escape(f"{prefix}assets/site/site.css", quote=True)
    page_css = html.escape(f"{prefix}assets/site/support.css", quote=True)
    script = html.escape(f"{prefix}assets/site/site.js", quote=True)
    page_script = html.escape(f"{prefix}assets/site/support.js", quote=True)
    icon = site_chrome._favicon_href(prefix)
    header = site_chrome.render_header("support", prefix)
    footer = site_chrome.render_footer(prefix)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Carryoo support for customers, driver partners, and fleet owners in Nashik.">
  <title>Carryoo Support</title>
  <link rel="icon" type="image/png" href="{icon}">
  <script>document.documentElement.classList.add("site-js");</script>
  <link rel="stylesheet" href="{css}">
  <link rel="stylesheet" href="{page_css}">
  <script src="{script}" defer></script>
  <script src="{page_script}" defer></script>
</head>
<body class="site-page site-page--support sup-page">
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
    page = site_chrome.ROOT / "support.html"
    page.write_text(render_page(""), encoding="utf-8", newline="\n")
    print(f"Wrote {page}")


if __name__ == "__main__":
    main()
