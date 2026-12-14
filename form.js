/* Lead capture for every form on the site (lead magnet, guides, contact).
   Each enquiry is emailed to Savannah through Web3Forms (web3forms.com, free).
   The access key is public by design: it only lets the site send to her inbox.
   If FORM_ENDPOINT is emptied, submitting opens the visitor's email app instead. */
var FORM_ENDPOINT = "https://api.web3forms.com/submit";
var WEB3FORMS_KEY = "78c310ca-4acf-48f6-81b4-dbb0c0aa5db0";
var FALLBACK_EMAIL = "savannahcarter30@gmail.com";

/* First-touch click id and UTM capture (pure client side, no third party). */
var ATTRIBUTION_KEY = "sc_attribution";
var ATTRIBUTION_PARAMS = ["gclid", "fbclid", "wbraid", "gbraid", "msclkid",
  "utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content"];

function readAttribution() {
  try {
    var raw = window.localStorage.getItem(ATTRIBUTION_KEY) || window.sessionStorage.getItem(ATTRIBUTION_KEY);
    var parsed = raw ? JSON.parse(raw) : {};
    return parsed && typeof parsed === "object" ? parsed : {};
  } catch (e) {
    return {};
  }
}

function captureAttribution() {
  var merged = readAttribution();
  var params = new URLSearchParams(window.location.search);
  ATTRIBUTION_PARAMS.forEach(function (key) {
    var value = params.get(key);
    if (value) merged[key] = value.slice(0, 300);
  });
  if (!merged.landing_page) merged.landing_page = window.location.href.slice(0, 500);
  if (!merged.referrer) merged.referrer = document.referrer ? document.referrer.slice(0, 500) : "direct";
  if (!merged.first_seen) merged.first_seen = new Date().toISOString();
  try {
    var s = JSON.stringify(merged);
    window.localStorage.setItem(ATTRIBUTION_KEY, s);
    window.sessionStorage.setItem(ATTRIBUTION_KEY, s);
  } catch (e) { /* storage blocked, carry on */ }
  return merged;
}

/* The single submit function. data = { form, name, email, phone, message, fields, attribution, company } */
function submitLead(data) {
  if (data.company) {
    /* Honeypot filled: silently accept and drop. */
    return Promise.resolve({ ok: true });
  }
  var payload = {
    form: data.form,
    name: data.name,
    email: data.email,
    phone: data.phone,
    message: data.message,
    fields: data.fields,
    attribution: data.attribution,
    submitted_at: new Date().toISOString()
  };

  if (FORM_ENDPOINT) {
    var flat = {
      access_key: WEB3FORMS_KEY,
      subject: "savannahcarter.co.nz: " + payload.form + (payload.name ? " from " + payload.name : ""),
      from_name: "savannahcarter.co.nz",
      replyto: payload.email,
      Form: payload.form,
      Name: payload.name,
      Email: payload.email,
      Phone: payload.phone,
      Message: payload.message
    };
    Object.keys(payload.fields || {}).forEach(function (key) {
      if (payload.fields[key]) flat[key.charAt(0).toUpperCase() + key.slice(1)] = payload.fields[key];
    });
    var att = payload.attribution || {};
    if (att.utm_source) flat["UTM source"] = att.utm_source;
    if (att.referrer) flat["Came from"] = att.referrer;
    if (att.landing_page) flat["Landing page"] = att.landing_page;
    flat["Page sent from"] = window.location.href;
    Object.keys(flat).forEach(function (k) { if (!flat[k]) delete flat[k]; });
    return fetch(FORM_ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(flat)
    }).then(function (res) {
      if (!res.ok) throw new Error("Bad response " + res.status);
      return res.json();
    }).then(function (j) {
      if (j && (j.success === false || j.success === "false")) throw new Error(j.message || "Not sent");
      return { ok: true };
    });
  }

  /* Fallback: prefilled email to the owner. */
  var lines = ["Form: " + payload.form];
  if (payload.name) lines.push("Name: " + payload.name);
  lines.push("Email: " + payload.email);
  if (payload.phone) lines.push("Phone: " + payload.phone);
  Object.keys(payload.fields || {}).forEach(function (key) {
    if (payload.fields[key]) lines.push(key.charAt(0).toUpperCase() + key.slice(1) + ": " + payload.fields[key]);
  });
  if (payload.message) lines.push("", "Message:", payload.message);
  var subject = "Website enquiry: " + payload.form + (payload.name ? " from " + payload.name : "");
  var href = "mailto:" + FALLBACK_EMAIL +
    "?subject=" + encodeURIComponent(subject) +
    "&body=" + encodeURIComponent(lines.join("\n"));
  window.location.href = href;
  return Promise.resolve({ ok: true, via: "mailto" });
}

(function () {
  "use strict";
  var forms = document.querySelectorAll("form[data-lead-form]");
  if (!forms.length) return;
  captureAttribution();

  var get = function (fd, key) { return String(fd.get(key) || ""); };

  forms.forEach(function (form) {
    var errorEl = form.querySelector("[data-form-error]");
    var button = form.querySelector('button[type="submit"]');
    var label = button ? button.textContent : "Send";

    var showError = function (msg) {
      if (!errorEl) return;
      errorEl.textContent = msg;
      errorEl.hidden = !msg;
    };

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var fd = new FormData(form);
      var email = get(fd, "email").trim();
      if (!email || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) {
        showError("Enter a valid email address");
        return;
      }
      var fields = {};
      (form.getAttribute("data-extra-fields") || "").split(",").filter(Boolean).forEach(function (name) {
        fields[name] = get(fd, name).slice(0, 500);
      });

      showError("");
      if (button) { button.disabled = true; button.textContent = "Sending"; }

      submitLead({
        form: form.getAttribute("data-form"),
        name: get(fd, "name").slice(0, 120),
        email: email.slice(0, 255),
        phone: get(fd, "phone").slice(0, 40),
        message: get(fd, "message").slice(0, 2000),
        company: get(fd, "company"),
        fields: fields,
        attribution: readAttribution()
      }).then(function () {
        var done = document.createElement("div");
        done.setAttribute("role", "status");
        done.className = "form-success" + (form.classList.contains("dark-form") ? " dark" : "");
        var p = document.createElement("p");
        p.textContent = form.getAttribute("data-success") || "Thanks. Check your inbox in the next few minutes.";
        done.appendChild(p);
        form.replaceWith(done);
      }).catch(function () {
        if (button) { button.disabled = false; button.textContent = label; }
        showError("That did not send. Try again in a moment.");
      });
    });
  });
})();
