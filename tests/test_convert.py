import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from darija_arabizi import convert, detect, to_arabic, to_arabizi, word_key  # noqa: E402
from darija_arabizi._words import WORDS  # noqa: E402


class ToArabic(unittest.TestCase):
    def check(self, latin, arabic, **kw):
        self.assertEqual(to_arabic(latin, **kw), arabic)

    def test_greetings(self):
        self.check("3la slama, kifach dayr?", "على سلامة، كيفاش داير؟")
        self.check("salam khoya, wach labas?", "سلام خويا، واش لاباس؟")

    def test_spelling_variants(self):
        for spelling in ("mzyan", "mezyan", "mzian", "Mezian", "mzzyan"):
            self.check(spelling, "مزيان")
        for spelling in ("chno", "shno", "xno", "chnou"):
            self.check(spelling, "شنو")

    def test_digits_as_letters(self):
        self.check("7bibti", "حبيبتي")
        self.check("t9ra", "تقرا")
        self.check("3'ali", "غالي")

    def test_numbers_stay_numbers(self):
        self.check("3ndi 2 dlflous", "عندي 2 د الفلوس")
        self.check("1,5", "1,5")

    def test_article(self):
        self.check("lmdrasa", "المدرسة")
        self.check("nnas", "الناس")
        self.check("rani fddar", "راني فالدار")
        self.check("flmaghrib", "فالمغرب")

    def test_present_tense_prefix(self):
        self.check("kanbghik", "كنبغيك")
        self.check("katdir", "كتدير")

    def test_feminine_ending(self):
        self.check("lmaghribiya zwina", "المغربية زوينة")

    def test_moroccan_g(self):
        self.check("ga3", "ڭاع")
        self.check("glass", "گلاس", g_letter="گ")
        self.check("ga3", "گاع", g_letter="گ")

    def test_phrases(self):
        self.check("l7amdolillah 3la kolchi", "الحمد لله على كلشي")
        self.check("sm7 lia, mafhemtch", "سمح لي، مافهمتش")

    def test_latin_words_kept(self):
        self.check("merci 3la wifi", "merci على wifi")
        self.check("wifi", "ويفي", keep_latin=False)

    def test_links_and_tags_kept(self):
        self.check("https://atteqni.com #darija @yeentech", "https://atteqni.com #darija @yeentech")

    def test_srt_timing_kept(self):
        srt = "1\n00:00:01,000 --> 00:00:03,500\nsalam, kidayrin?\n"
        self.assertEqual(to_arabic(srt), "1\n00:00:01,000 --> 00:00:03,500\nسلام، كيدايرين؟\n")

    def test_no_punctuation_option(self):
        self.check("wach labas?", "واش لاباس?", punctuation=False)


class ToArabizi(unittest.TestCase):
    def test_sentence(self):
        self.assertEqual(to_arabizi("على سلامة، كيفاش داير؟"), "3la slama, kifach dayr?")

    def test_rules(self):
        self.assertEqual(to_arabizi("زوينة"), "zwina")
        self.assertEqual(to_arabizi("الدار"), "ddar")
        self.assertEqual(to_arabizi("المدرسة"), "lmdrasa")
        self.assertEqual(to_arabizi("للدار"), "lddar")
        self.assertEqual(to_arabizi("نمشي"), "nmchi")

    def test_harakat_removed(self):
        self.assertEqual(to_arabizi("سَلَام"), "salam")

    def test_styles(self):
        self.assertEqual(to_arabizi("شنو قلتي", ch="x", q="q"), "xno qlti")
        self.assertEqual(to_arabizi("شحال", ch="sh"), "sh7al")

    def test_phrase(self):
        self.assertEqual(to_arabizi("الحمد لله"), "l7amdolillah")


class RoundTrip(unittest.TestCase):
    def test_dictionary_round_trip(self):
        for arabic, spellings in WORDS:
            self.assertEqual(to_arabic(spellings[0], keep_latin=False), arabic, spellings[0])

    def test_sentences(self):
        for text in ("salam khoya, wach labas?", "kanbghik bzaf a 7bibti", "flmaghrib kolchi mzyan"):
            self.assertEqual(to_arabizi(to_arabic(text)), text)


class Helpers(unittest.TestCase):
    def test_detect(self):
        self.assertEqual(detect("كيفاش"), "arabic")
        self.assertEqual(detect("kifach"), "arabizi")
        self.assertEqual(detect("123"), "unknown")

    def test_convert_auto(self):
        self.assertEqual(convert("kifach"), "كيفاش")
        self.assertEqual(convert("كيفاش"), "kifach")

    def test_word_key(self):
        self.assertEqual(word_key("mezyan"), word_key("mzian"))

    def test_cli(self):
        env = dict(os.environ, PYTHONPATH=os.path.join(os.path.dirname(__file__), "..", "src"),
                   PYTHONIOENCODING="utf-8")
        out = subprocess.run([sys.executable, "-m", "darija_arabizi", "3la", "slama"],
                             capture_output=True, env=env, check=True)
        self.assertEqual(out.stdout.decode("utf-8").strip(), "على سلامة")


if __name__ == "__main__":
    unittest.main()
