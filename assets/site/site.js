/* Shared site behaviour: mobile navigation only.
   Legal print, table of contents, and in-page anchors stay in assets/legal/legal.js. */
(function () {
  "use strict";

  var toggle = document.querySelector("[data-site-nav-toggle]");
  var panel = document.querySelector("[data-site-nav-panel]");
  if (!toggle || !panel) return;

  var label = toggle.querySelector("[data-site-nav-label]");
  var desktopQuery = window.matchMedia("(min-width: 900px)");

  function setOpen(isOpen, moveFocus) {
    toggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
    panel.classList.toggle("is-open", isOpen);
    if (label) label.textContent = isOpen ? "Close" : "Menu";
    if (!moveFocus) return;
    if (isOpen) {
      var first = panel.querySelector("a");
      if (first) first.focus();
    } else {
      toggle.focus();
    }
  }

  setOpen(toggle.getAttribute("data-site-nav-initial") === "open", false);

  toggle.addEventListener("click", function () {
    var isOpen = toggle.getAttribute("aria-expanded") === "true";
    setOpen(!isOpen, !isOpen);
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true" && !desktopQuery.matches) {
      setOpen(false, true);
    }
  });

  panel.addEventListener("click", function (event) {
    var link = event.target && event.target.closest ? event.target.closest("a") : null;
    if (link && !desktopQuery.matches) setOpen(false, false);
  });

  function onBreakpoint(event) {
    if (event.matches) setOpen(false, false);
  }

  if (typeof desktopQuery.addEventListener === "function") {
    desktopQuery.addEventListener("change", onBreakpoint);
  } else if (typeof desktopQuery.addListener === "function") {
    desktopQuery.addListener(onBreakpoint);
  }
})();
