/**
 * Lead form backend on Google Apps Script + Google Sheets.
 *
 * Deploy: Extensions > Apps Script in any Google account, paste this file,
 * set the constants, then Deploy > New deployment > Web app,
 * "Execute as: Me", "Who has access: Anyone". Post your form to the /exec URL.
 *
 * Rules this follows:
 *  - Opens the sheet by ID (openById). getActiveSpreadsheet() returns null in a
 *    web app that isn't bound to the sheet, and fails silently.
 *  - Re-checks the honeypot and work email on the server. Browser checks can be skipped.
 *  - Test leads (email containing +test, or name "test") are never logged as real
 *    leads and never trigger alerts.
 *  - Keeps every UTM, gclid, gbraid and fbclid that the page passed in.
 */
var SHEET_ID = "PASTE_YOUR_SHEET_ID";
var TAB = "Leads";
var ALERT_TO = "owner@yourcompany.com";            // comma-separate for several people
var FREE = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "icloud.com", "rediffmail.com", "yahoo.co.in"];
var FIELDS = ["name", "email", "phone", "company", "budget", "message", "page",
              "utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term",
              "gclid", "gbraid", "fbclid"];

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p.website) return reply_(true);                              // honeypot filled: bot
  var email = String(p.email || "").trim().toLowerCase();
  var domain = email.split("@")[1] || "";
  if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/.test(email) || FREE.indexOf(domain) > -1) return reply_(false, "work email required");
  if (String(p.phone || "").replace(/\D/g, "").length < 10) return reply_(false, "phone too short");

  var isTest = /\+test@/.test(email) || /^test\b/i.test(String(p.name || ""));
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(isTest ? TAB + " (tests)" : TAB);
    if (!sh) throw new Error("Missing tab: " + (isTest ? TAB + " (tests)" : TAB));
    if (sh.getLastRow() === 0) sh.appendRow(["received_at"].concat(FIELDS));
    sh.appendRow([new Date()].concat(FIELDS.map(function (f) { return String(p[f] || "").slice(0, 2000); })));
  } finally {
    lock.releaseLock();
  }
  if (!isTest) alert_(p);
  return reply_(true);
}

function alert_(p) {
  var subject = "New lead: " + (p.company || p.name) + (p.utm_source ? " (" + p.utm_source + ")" : "");
  var body = FIELDS.filter(function (f) { return p[f]; }).map(function (f) { return f + ": " + p[f]; }).join("\n");
  MailApp.sendEmail(ALERT_TO, subject, body);
}

function reply_(ok, why) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok, error: why || null }))
    .setMimeType(ContentService.MimeType.JSON);
}

/** Run once from the editor to check the sheet ID and permissions before going live. */
function selfTest() {
  var r = doPost({ parameter: { name: "Test Lead", email: "you+test@yourcompany.com", phone: "9876543210", company: "Test" } });
  Logger.log(r.getContent());
}
