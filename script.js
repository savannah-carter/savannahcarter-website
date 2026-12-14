/* Savannah Carter site: mobile menu, scroll reveal, footer year, holding cost calculator.
   FAQ accordions use native <details>, so they work without this file. */
(function () {
  "use strict";
  document.documentElement.classList.remove("no-js");

  /* Mobile menu */
  var btn = document.querySelector("[data-menu-toggle]");
  var mobileNav = document.getElementById("mobile-nav");
  if (btn && mobileNav) {
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", open ? "false" : "true");
      btn.textContent = open ? "Menu" : "Close";
      mobileNav.hidden = open;
    });
  }

  /* Scroll reveal */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-in");
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );
    reveals.forEach(function (node) { observer.observe(node); });
  } else {
    reveals.forEach(function (node) { node.classList.add("is-in"); });
  }

  /* Footer year */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  /* Holding cost calculator */
  var calc = document.querySelector("[data-calculator]");
  if (calc) {
    var money = function (n) {
      return n.toLocaleString("en-NZ", { style: "currency", currency: "NZD", maximumFractionDigits: 0 });
    };
    var read = function (key) {
      var el = calc.querySelector("#hc-" + key);
      return Math.max(0, Number(el.value) || 0);
    };
    var out = function (key, value) {
      var el = calc.querySelector('[data-out="' + key + '"]');
      if (el) el.textContent = money(value);
    };
    var update = function () {
      var purchase = read("purchase");
      var deposit = read("deposit");
      var rate = read("rate");
      var weeks = read("weeks");
      var borrowed = Math.max(purchase - deposit, 0);
      var interest = (borrowed * (rate / 100) * weeks) / 52;
      var rates = (read("rates") * weeks) / 52;
      var insurance = (read("insurance") * weeks) / 52;
      var other = read("other") * weeks;
      var total = interest + rates + insurance + other;
      var perWeek = weeks > 0 ? total / weeks : 0;
      out("interest", interest);
      out("rates", rates);
      out("insurance", insurance);
      out("other", other);
      out("total", total);
      out("perWeek", perWeek);
    };
    calc.addEventListener("input", update);
    update();
  }
})();
