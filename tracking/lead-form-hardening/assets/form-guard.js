/* form-guard.js: one validation layer for every lead form on a page.
   Hero, footer and popup forms all use the same rules, so a lead that the
   hero rejects can't sneak in through the popup.

   Usage: add data-lead-form to each <form>, give inputs these names:
     name, email, phone, company, (optional) budget, and a hidden honeypot:
     <input type="text" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
   Then: <script src="form-guard.js"></script>

   Each field shows its error on blur (when the person leaves it), not while typing,
   and again on submit. Errors are linked with aria-describedby for screen readers. */
(function () {
  "use strict";

  var FREE_DOMAINS = [
    "gmail.com", "googlemail.com", "yahoo.com", "yahoo.co.in", "yahoo.in", "hotmail.com", "outlook.com",
    "live.com", "msn.com", "icloud.com", "me.com", "aol.com", "proton.me", "protonmail.com",
    "rediffmail.com", "zoho.com", "zohomail.in", "yandex.com", "gmx.com", "mail.com", "tutanota.com"
  ];
  var MIN_PHONE_DIGITS = 10;

  var RULES = {
    name: function (v) { return v.trim().length >= 2 ? "" : "Enter your name."; },
    company: function (v) { return v.trim().length >= 2 ? "" : "Enter your company name."; },
    email: function (v) {
      v = v.trim().toLowerCase();
      if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/.test(v)) return "Enter a valid email address.";
      var domain = v.split("@")[1];
      if (FREE_DOMAINS.indexOf(domain) > -1) return "Please use your work email.";
      return "";
    },
    phone: function (v) {
      var d = v.replace(/\D/g, "");
      return d.length >= MIN_PHONE_DIGITS ? "" : "Enter a phone number with at least " + MIN_PHONE_DIGITS + " digits.";
    },
    budget: function (v) { return v ? "" : "Pick a budget range."; }
  };

  function errorEl(input) {
    var id = (input.form.id || "lead") + "-" + input.name + "-err";
    var el = document.getElementById(id);
    if (!el) {
      el = document.createElement("p");
      el.id = id;
      el.className = "field-error";
      el.setAttribute("role", "alert");
      input.insertAdjacentElement("afterend", el);
      input.setAttribute("aria-describedby", id);
    }
    return el;
  }

  function check(input) {
    var rule = RULES[input.name];
    if (!rule) return true;
    var msg = rule(input.value || "");
    errorEl(input).textContent = msg;
    input.setAttribute("aria-invalid", msg ? "true" : "false");
    return !msg;
  }

  function wire(form) {
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!RULES[el.name]) return;
      el.required = true;
      el.addEventListener("blur", function () { check(el); });
      el.addEventListener("input", function () { if (el.getAttribute("aria-invalid") === "true") check(el); });
    });
    form.addEventListener("submit", function (e) {
      var hp = form.querySelector('[name="website"]');
      if (hp && hp.value) { e.preventDefault(); return; }          /* bot: drop silently */
      var ok = true, first = null;
      Array.prototype.forEach.call(form.elements, function (el) {
        if (RULES[el.name] && !check(el)) { ok = false; first = first || el; }
      });
      if (!ok) { e.preventDefault(); first.focus(); }
    });
  }

  document.querySelectorAll("form[data-lead-form]").forEach(wire);
  window.FormGuard = { rules: RULES, freeDomains: FREE_DOMAINS, check: check };
})();
