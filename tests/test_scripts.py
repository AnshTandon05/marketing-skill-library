"""Tests for every script in the library. Run: python -m unittest discover tests"""
import csv
import importlib.util
import io
import os
import pathlib
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(rel):
    path = ROOT / rel
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


kw = load("content/seo-keyword-validation/scripts/keyword_check.py")
bp = load("ops/brand-guardrails/scripts/banned_phrases.py")
utm = load("tracking/conversion-tracking-audit/scripts/utm_builder.py")
wa = load("channels/whatsapp-broadcast-campaign/scripts/whatsapp_list_clean.py")
sb = load("channels/outreach-list-hygiene/scripts/send_batches.py")
rfp = load("ops/agency-rfp-scoring/scripts/rfp_score.py")
st = load("paid/google-ads-account-audit/scripts/search_terms_triage.py")
sr = load("web/static-landing-page/scripts/safe_replace.py")
cd = load("enablement/ai-deck-stylesheet/assets/copy_diff.py")


class KeywordCheck(unittest.TestCase):
    DRAFT = """# Store network uptime for chains
Store network uptime decides sales. Store-network uptime drops when one link fails.
Failover to 4G backup keeps tills alive. Retail SD-WAN helps store network uptime.
Plan store network uptime per store. See [our failover guide](/failover/),
[dual SIM routers](/dual-sim-router/) and [managed networks](https://example.com/managed/).
"""

    def test_counts_and_links(self):
        r = kw.check(self.DRAFT, "store network uptime", ["retail sd-wan"], ["failover", "4g backup", "pos"],
                     title="Store network uptime: a guide for retail chains", meta="x" * 120, site="example.com")
        byname = {c["check"]: c for c in r["checks"]}
        self.assertIn("5x", byname["primary keyword"]["detail"])
        self.assertTrue(byname["primary keyword"]["ok"])
        self.assertTrue(byname["internal links"]["ok"])
        self.assertTrue(r["passed"])

    def test_fails_long_title_and_repeat_links(self):
        d = self.DRAFT + "\n[again](/failover/) and [click here](/x/)"
        r = kw.check(d, "store network uptime", title="t" * 61, meta="short")
        fails = {c["check"] for c in r["checks"] if not c["ok"]}
        self.assertTrue({"title tag", "meta description", "no repeated link targets", "descriptive anchors"} <= fails)
        self.assertFalse(r["passed"])

    def test_phrase_boundaries(self):
        self.assertEqual(kw.count_phrase("wan wans swan WAN", "wan"), 2)


class BannedPhrases(unittest.TestCase):
    def setUp(self):
        self.rules = bp.load_rules(None)

    def test_catches_banned_dash_exclaim(self):
        hits = bp.scan_text("A seamless, end to end platform \u2014 buy now!", self.rules, ".md")
        kinds = sorted({h[1] for h in hits})
        self.assertEqual(kinds, ["banned phrase", "em dash", "exclamation mark"])
        self.assertEqual(sum(1 for h in hits if h[1] == "banned phrase"), 2)

    def test_allow_list_and_code(self):
        rules = dict(self.rules, allow=["next-generation firewall"])
        self.assertEqual(bp.scan_text("A next-generation firewall.", rules, ".md"), [])
        self.assertEqual([h for h in bp.scan_text("if (!ok) return;", rules, ".js") if h[1] == "exclamation mark"], [])

    def test_css_comment_counts(self):
        hits = bp.scan_text("/* robust grid */ .a{}", self.rules, ".css")
        self.assertEqual(hits[0][1], "banned phrase")

    def test_signoff(self):
        rules = dict(self.rules, needs_signoff=[r"99\.9%"])
        self.assertEqual(bp.scan_text("99.9% uptime", rules, ".md")[0][1], "needs sign-off")


class UTM(unittest.TestCase):
    def test_build(self):
        u = utm.build("https://ex.com/retail/?ref=1&utm_source=old", "Meta", "paid social", "Retail Q1 2027", "A1 Store")
        self.assertEqual(u, "https://ex.com/retail/?ref=1&utm_source=meta&utm_medium=paid-social"
                            "&utm_campaign=retail-q1-2027&utm_content=a1-store")

    def test_rejects_unknown_source(self):
        with self.assertRaises(ValueError):
            utm.build("https://ex.com", "facebook-ads", "cpc", "x")
        self.assertIn("utm_source=fb", utm.build("https://ex.com", "fb", "cpc", "x", allow_new=True))


class WhatsAppClean(unittest.TestCase):
    def test_normalise(self):
        cases = {"90000 12345": "+919000012345", "+91-90000-12345": "+919000012345", "09000012345": "+919000012345",
                 "0091 9000012345": "+919000012345", "919000012345": "+919000012345", "+14155550123": "+14155550123"}
        for raw, want in cases.items():
            self.assertEqual(wa.normalise(raw)[0], want, raw)
        self.assertEqual(wa.normalise("044 2345 6789")[1], "landline or invalid (Indian mobiles start 6-9)")
        self.assertEqual(wa.normalise("9999999999")[1], "looks fake")
        self.assertIsNone(wa.normalise("90000")[0])

    def test_clean_dedupes_and_optout(self):
        rows = [{"p": "9000012345"}, {"p": "+91 90000 12345"}, {"p": "7000000000"}, {"p": "abc"}]
        kept, rej = wa.clean(rows, "p", frozenset({"+917000000000"}))
        self.assertEqual(len(kept), 1)
        self.assertEqual(sorted(r["reason"] for r in rej), ["contains letters", "duplicate", "opted out"])


class SendBatches(unittest.TestCase):
    def test_order_and_hold(self):
        rows = [{"email": f"v{i}@a.com", "status": "valid", "wave": "2" if i % 2 else "1"} for i in range(5)]
        rows += [{"email": f"c{i}@a.com", "status": "accept_all", "wave": "1"} for i in range(4)]
        rows += [{"email": "x@a.com", "status": "invalid"}, {"email": "V0@a.com", "status": "valid"}]
        days, hold, n_valid = sb.plan(rows, "status", "wave", daily=3, catchall_daily=2)
        self.assertEqual(n_valid, 5)
        self.assertEqual([len(d) for d in days], [3, 2, 2, 2])
        self.assertTrue(all(r["wave"] == "1" for r in days[0][:3]))
        self.assertEqual(days[-1][0]["status_normalised"], "catch-all")
        self.assertEqual(len(hold), 1)

    def test_workdays_skip_weekend(self):
        import datetime as dt
        d = sb.workdays(dt.date(2027, 1, 8), 3)          # a Friday
        self.assertEqual([x.weekday() for x in d], [4, 0, 1])


class RFP(unittest.TestCase):
    def test_score(self):
        rows = []
        for v, s in (("A", 5), ("B", 3)):
            for c in rfp.DEFAULT_WEIGHTS:
                rows.append({"vendor": v, "criterion": c, "score": str(s), "evidence": "seen in proposal"})
        ranking, problems = rfp.score(rows, rfp.DEFAULT_WEIGHTS)
        self.assertEqual([r[0] for r in ranking], ["A", "B"])
        self.assertEqual(ranking[0][1], 100.0)
        self.assertEqual(ranking[1][1], 60.0)
        self.assertEqual(problems, [])

    def test_requires_evidence_and_weights(self):
        rows = [{"vendor": "A", "criterion": "Relevant proof", "score": "4", "evidence": ""}]
        _, problems = rfp.score(rows, rfp.DEFAULT_WEIGHTS)
        self.assertTrue(any("no evidence" in p for p in problems))
        with self.assertRaises(ValueError):
            rfp.score(rows, {"x": 50})


class SearchTerms(unittest.TestCase):
    REPORT = "Search terms report\nAll time\nSearch term,Match type,Clicks,Cost,Conversions\n" \
             "sd-wan vendors india,Phrase,40,\"4,200.00\",2\n" \
             "sd wan jobs bangalore,Broad,12,900,0\n" \
             "home wifi router price,Broad,30,\"1,800\",0\n" \
             "router price list,Broad,22,\"1,650\",0\n" \
             "router price 4g,Broad,9,\"1,200\",0\n" \
             "router price dealer,Broad,9,\"1,100\",0\n" \
             "Total: Search terms,,,9850,2\n"

    def test_triage(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write(self.REPORT)
        try:
            rows = st.read_report(f.name)
        finally:
            os.unlink(f.name)
        terms, phrase = st.triage(rows, waste=1000, protect=["sd-wan"])
        got = {t["term"]: t["reason"] for t in terms}
        self.assertNotIn("sd-wan vendors india", got)
        self.assertEqual(got["home wifi router price"], "unwanted intent")
        self.assertIn("no conversions", got["router price list"])
        self.assertIn(("price", 4), phrase)


class SafeReplace(unittest.TestCase):
    def test_once_only(self):
        self.assertEqual(sr.replace_once("<h1>A</h1><p>B</p>", "<h1>A</h1>", "<h1>C</h1>"), "<h1>C</h1><p>B</p>")
        for bad in ("<p>", "<h2>"):
            with self.assertRaises(ValueError):
                sr.replace_once("<p>1</p><p>2</p>", bad, "x")


class CopyDiff(unittest.TestCase):
    def test_same_and_changed(self):
        md = "# A store offline\n\nis a store **not selling**."
        same = "<section><h1>A store offline</h1><p>is a store <b>not selling</b>.</p></section><style>.x{}</style>"
        changed = "<section><h1>A store offline</h1><p>is a store that is not selling.</p></section>"
        self.assertEqual(cd.norm(cd.words_from_md(md)), cd.norm(cd.words_from_html(same)))
        self.assertNotEqual(cd.norm(cd.words_from_md(md)), cd.norm(cd.words_from_html(changed)))


if __name__ == "__main__":
    unittest.main()
