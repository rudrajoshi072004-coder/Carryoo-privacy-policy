/* ==========================================================================
   Carryoo Legal Design System Utilities
   Dependency-free vanilla JS: TOC scrollspy, mobile TOC, anchor nav, print.
   ========================================================================== */

(function () {
  "use strict";

  var prefersReducedMotion =
    typeof window.matchMedia === "function" &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function initMobileToc() {
    var toggle = document.querySelector("[data-legal-toc-toggle]");
    var panel = document.querySelector("[data-legal-toc-panel]");
    if (!toggle || !panel) return;

    function setExpanded(isOpen) {
      toggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
      panel.hidden = !isOpen;
    }

    // Start collapsed when JS is active; remains visible when JS is disabled.
    setExpanded(false);

    toggle.addEventListener("click", function () {
      var isOpen = toggle.getAttribute("aria-expanded") === "true";
      setExpanded(!isOpen);
    });

    panel.addEventListener("click", function (event) {
      var link = event.target && event.target.closest ? event.target.closest("a[href^='#']") : null;
      if (link) {
        setExpanded(false);
      }
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setExpanded(false);
        toggle.focus();
      }
    });
  }

  function initPrintButtons() {
    var buttons = document.querySelectorAll("[data-legal-print]");
    if (!buttons || !buttons.length) return;

    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        if (typeof window.print === "function") {
          window.print();
        }
      });
    });
  }

  function focusTarget(target) {
    if (!target) return;
    if (!target.hasAttribute("tabindex")) {
      target.setAttribute("tabindex", "-1");
    }
    try {
      target.focus({ preventScroll: true });
    } catch (e) {
      target.focus();
    }
  }

  function getAnchorOffset() {
    var page = document.querySelector(".legal-page");
    var raw = page ? window.getComputedStyle(page).getPropertyValue("--legal-anchor-offset") : "";
    var parsed = parseInt(raw, 10);
    return isNaN(parsed) ? 88 : parsed;
  }

  function collapseMobileToc() {
    var toggle = document.querySelector("[data-legal-toc-toggle]");
    var panel = document.querySelector("[data-legal-toc-panel]");
    if (!toggle || !panel) return;
    if (toggle.getAttribute("aria-expanded") === "true" || !panel.hidden) {
      toggle.setAttribute("aria-expanded", "false");
      panel.hidden = true;
      // Force synchronous reflow so target coordinates reflect the collapsed TOC height.
      void panel.offsetHeight;
    }
  }

  function initAnchorNavigation() {
    var links = document.querySelectorAll(".legal-toc__link[href^='#']");
    if (!links || !links.length) return;

    links.forEach(function (link) {
      link.addEventListener("click", function (event) {
        var href = link.getAttribute("href");
        if (!href || href === "#") return;

        var targetId = href.slice(1);
        var target = document.getElementById(targetId);
        if (!target) return;

        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button !== 0) {
          return;
        }
        event.preventDefault();

        if (link.closest("[data-legal-toc-panel]")) {
          collapseMobileToc();
        }

        var top = target.getBoundingClientRect().top + window.pageYOffset - getAnchorOffset();
        window.scrollTo({
          top: Math.max(0, top),
          behavior: prefersReducedMotion ? "auto" : "smooth"
        });
        focusTarget(target);

        if (window.history && typeof window.history.pushState === "function") {
          window.history.pushState(null, "", "#" + targetId);
        } else {
          window.location.hash = targetId;
        }
        window.dispatchEvent(new CustomEvent("legal:toc-select", { detail: { id: targetId } }));
      });
    });
  }

  function initScrollableTables() {
    var wraps = Array.prototype.slice.call(document.querySelectorAll(".legal-page .table-wrap"));
    if (!wraps.length) return;

    function updateWrap(wrap) {
      var isOverflowing = wrap.scrollWidth > wrap.clientWidth + 2;
      wrap.classList.toggle("is-scrollable", isOverflowing);
      if (isOverflowing) {
        if (!wrap.hasAttribute("tabindex")) wrap.setAttribute("tabindex", "0");
        if (!wrap.hasAttribute("role")) wrap.setAttribute("role", "region");
        if (!wrap.hasAttribute("aria-label")) wrap.setAttribute("aria-label", "Scrollable table");
        var atEnd = wrap.scrollLeft + wrap.clientWidth >= wrap.scrollWidth - 4;
        wrap.classList.toggle("is-scrolled-end", atEnd);
      } else {
        wrap.classList.remove("is-scrolled-end");
      }
    }

    wraps.forEach(function (wrap) {
      updateWrap(wrap);
      wrap.addEventListener("scroll", function () {
        updateWrap(wrap);
      }, { passive: true });
    });

    window.addEventListener("resize", function () {
      wraps.forEach(updateWrap);
    }, { passive: true });
  }

  function initActiveSectionObserver() {
    var tocLinks = Array.prototype.slice.call(
      document.querySelectorAll(".legal-toc__link[href^='#']")
    );
    if (!tocLinks.length) return;

    var idToLinks = Object.create(null);
    var targets = [];
    var seenIds = Object.create(null);

    tocLinks.forEach(function (link) {
      var href = link.getAttribute("href");
      if (!href || href.length < 2) return;
      var id = href.slice(1);
      if (!idToLinks[id]) idToLinks[id] = [];
      idToLinks[id].push(link);

      if (!seenIds[id]) {
        var el = document.getElementById(id);
        if (el) {
          seenIds[id] = true;
          targets.push(el);
        }
      }
    });

    if (!targets.length) return;

    function setActive(activeId) {
      tocLinks.forEach(function (link) {
        link.classList.remove("is-active");
        link.removeAttribute("aria-current");
      });
      var matching = idToLinks[activeId];
      if (matching) {
        matching.forEach(function (link) {
          link.classList.add("is-active");
          link.setAttribute("aria-current", "true");
          if (link.closest(".legal-sidebar") && typeof link.scrollIntoView === "function") {
            link.scrollIntoView({ block: "nearest", inline: "nearest" });
          }
        });
      }
    }

    var initialHash = "";
    try {
      initialHash = window.location.hash ? decodeURIComponent(window.location.hash.slice(1)) : "";
    } catch (e) {
      initialHash = "";
    }
    if (initialHash && idToLinks[initialHash]) {
      setActive(initialHash);
    } else {
      setActive(targets[0].id);
    }

    window.addEventListener("legal:toc-select", function (event) {
      if (event.detail && event.detail.id && idToLinks[event.detail.id]) {
        setActive(event.detail.id);
      }
    });

    function syncFromHash() {
      var hashId = "";
      try {
        hashId = window.location.hash ? decodeURIComponent(window.location.hash.slice(1)) : "";
      } catch (e) {
        hashId = "";
      }
      if (hashId && idToLinks[hashId]) {
        setActive(hashId);
      }
    }

    window.addEventListener("hashchange", syncFromHash);
    window.addEventListener("popstate", syncFromHash);

    window.addEventListener("scroll", function () {
      if (window.scrollY <= 8) {
        setActive(targets[0].id);
      } else if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) {
        setActive(targets[targets.length - 1].id);
      }
    }, { passive: true });

    if (typeof window.IntersectionObserver !== "function") {
      return;
    }

    var observer = new window.IntersectionObserver(
      function (entries) {
        var visible = entries.filter(function (entry) {
          return entry.isIntersecting;
        });
        if (!visible.length) return;

        visible.sort(function (a, b) {
          return a.boundingClientRect.top - b.boundingClientRect.top;
        });
        setActive(visible[0].target.id);
      },
      {
        rootMargin: "-96px 0px -65% 0px",
        threshold: 0
      }
    );

    targets.forEach(function (target) {
      observer.observe(target);
    });
  }

  function init() {
    initMobileToc();
    initPrintButtons();
    initAnchorNavigation();
    initActiveSectionObserver();
    initScrollableTables();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
