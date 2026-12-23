/* Support page: FAQ category filter and search. */
(function () {
  "use strict";

  var list = document.getElementById("faqList");
  if (!list) return;

  var items = Array.prototype.slice.call(list.querySelectorAll("[data-tags]"));
  var empty = document.getElementById("faqEmpty");
  var search = document.getElementById("helpSearch");
  var buttons = Array.prototype.slice.call(document.querySelectorAll("[data-filter]"));
  var filter = "all";

  function apply() {
    var query = search && search.value ? search.value.trim().toLowerCase() : "";
    var shown = 0;
    items.forEach(function (item) {
      var tags = (item.getAttribute("data-tags") || "").split(/\s+/);
      var text = (item.textContent || "").toLowerCase();
      var tagOk = filter === "all" || tags.indexOf(filter) !== -1;
      var textOk = !query || text.indexOf(query) !== -1;
      var visible = tagOk && textOk;
      item.hidden = !visible;
      if (visible) shown += 1;
    });
    if (empty) empty.hidden = shown !== 0;
  }

  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      filter = button.getAttribute("data-filter") || "all";
      buttons.forEach(function (other) {
        var active = other === button;
        other.classList.toggle("is-active", active);
        other.setAttribute("aria-pressed", active ? "true" : "false");
      });
      apply();
    });
  });

  if (search) search.addEventListener("input", apply);
  apply();
})();
