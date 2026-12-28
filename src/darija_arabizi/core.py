"""Convert Moroccan Darija between Arabizi (Latin letters and digits) and Arabic script."""

import re

from ._words import LATIN_WORDS, WORDS

__all__ = ["to_arabic", "to_arabizi", "convert", "detect", "word_key"]

# --------------------------------------------------------------------------
# Shared helpers
# --------------------------------------------------------------------------

_ARABIC_LETTER = re.compile(r"[\u0621-\u064A\u0660-\u0669\u066E-\u06D3\u06FA-\u06FF]")
_LATIN_LETTER = re.compile(r"[A-Za-z\u00C0-\u024F]")
_TASHKEEL = re.compile(r"[\u064B-\u0652\u0670\u0640]")  # harakat, dagger alif, tatweel
_SRT_TIME = re.compile(r"^\s*\d{1,2}:\d{2}:\d{2}[,.]\d{1,3}\s*-->\s*\d{1,2}:\d{2}:\d{2}[,.]\d{1,3}")
_KEEP_CHUNK = re.compile(r"^(https?://|www\.|@|#)|^[^\s@]+@[^\s@]+\.[a-z]{2,}$", re.I)


def detect(text):
    """Return ``"arabic"``, ``"arabizi"`` or ``"unknown"`` for a piece of text."""
    arabic = len(_ARABIC_LETTER.findall(text))
    latin = len(_LATIN_LETTER.findall(text))
    if arabic == latin == 0:
        return "unknown"
    return "arabic" if arabic >= latin else "arabizi"


def word_key(word):
    """Normalise an Arabizi spelling so that common variants match.

    ``mezyan``, ``mzyan`` and ``mzian`` all give the same key.
    """
    w = word.lower().replace("’", "'")
    w = w.replace("é", "e").replace("è", "e").replace("ê", "e").replace("à", "a")
    w = w.replace("sh", "ch").replace("x", "ch").replace("ou", "u").replace("o", "u")
    w = w.replace("y", "i").replace("e", "")
    w = re.sub(r"(.)\1+", r"\1", w)
    return w


# --------------------------------------------------------------------------
# Dictionary
# --------------------------------------------------------------------------

_EXACT = {}  # exact lower-case spelling -> arabic
_BY_KEY = {}  # normalised spelling -> arabic
_PHRASES = []  # (list of words, arabic) for multi-word spellings
_TO_LATIN = {}  # arabic -> preferred arabizi
_AR_PHRASES = []  # (arabic phrase, arabizi) for multi-word arabic entries

for _arabic, _spellings in WORDS:
    _TO_LATIN.setdefault(_arabic, _spellings[0])
    if " " in _arabic:
        _AR_PHRASES.append((_arabic, _spellings[0]))
    for _s in _spellings:
        _s = _s.lower()
        if " " in _s:
            _PHRASES.append((_s.split(), _arabic))
            continue
        _EXACT.setdefault(_s, _arabic)
        _BY_KEY.setdefault(word_key(_s), _arabic)

_PHRASES.sort(key=lambda item: -len(item[0]))
_AR_PHRASES.sort(key=lambda item: -len(item[0]))


def _lookup(word):
    w = word.lower()
    if w in _EXACT:
        return _EXACT[w]
    if len(w) > 2:
        return _BY_KEY.get(word_key(w))
    return None


# --------------------------------------------------------------------------
# Arabizi -> Arabic
# --------------------------------------------------------------------------

# Multi-letter units first; the order matters.
_UNITS = [
    ("tch", "تش"), ("3'", "غ"), ("7'", "خ"), ("6'", "ظ"), ("9'", "ض"),
    ("ch", "ش"), ("sh", "ش"), ("kh", "خ"), ("gh", "غ"), ("dj", "ج"), ("ph", "ف"),
    ("ou", "V_U"), ("oo", "V_U"), ("ee", "V_I"), ("ii", "V_I"), ("aa", "V_A"),
]

_CONSONANTS = {
    "b": "ب", "t": "ت", "j": "ج", "d": "د", "r": "ر", "z": "ز", "s": "س", "f": "ف",
    "q": "ق", "k": "ك", "l": "ل", "m": "م", "n": "ن", "h": "ه", "w": "و", "y": "ي",
    "p": "ب", "v": "ڤ", "x": "ش", "2": "ء", "3": "ع", "4": "غ", "5": "خ", "6": "ط",
    "7": "ح", "8": "ه", "9": "ق",
}
_VOWELS = {"a": "V_A", "e": "V_E", "i": "V_I", "o": "V_U", "u": "V_U", "é": "V_I",
           "è": "V_E", "ê": "V_E", "à": "V_A"}
_SUN = set("tdrzsnl")
_ARTICLE_PREFIXES = (("fl", "فال"), ("bl", "بال"), ("wl", "وال"), ("l", "ال"))


def _units(word, g_letter):
    """Split a lower-case Arabizi word into consonant letters and vowel marks."""
    out = []
    i = 0
    while i < len(word):
        for latin, arabic in _UNITS:
            if word.startswith(latin, i):
                out.append(arabic)
                i += len(latin)
                break
        else:
            ch = word[i]
            if ch == "c":
                nxt = word[i + 1:i + 2]
                out.append("س" if nxt in ("e", "i", "y") else "ك")
            elif ch == "g":
                out.append(g_letter)
            elif ch in _CONSONANTS:
                out.append(_CONSONANTS[ch])
            elif ch in _VOWELS:
                out.append(_VOWELS[ch])
            elif ch in "'’-":
                pass
            else:
                out.append(ch)
            i += 1
    return out


def _spell(word, g_letter):
    """Rule-based spelling of one Arabizi word in Arabic script."""
    # "kanbghi", "katdir", "kaydir": the present-tense prefix keeps no alif.
    if len(word) > 5 and re.match(r"ka[nty][^aeiou]", word):
        word = "k" + word[2:]
    # Doubled consonants carry no letter of their own in Arabic script.
    word = re.sub(r"([b-df-hj-np-tv-z2-9])\1+", r"\1", word)
    units = _units(word, g_letter)
    out = []
    last = len(units) - 1
    for i, u in enumerate(units):
        if u == "V_A":
            out.append("ا")
        elif u == "V_I":
            out.append("ا" if i == 0 else "ي")
        elif u == "V_U":
            out.append("ا" if i == 0 and word[:2] not in ("ou", "oo") else "و")
        elif u == "V_E":
            if i == 0:
                out.append("ا")
            elif i == last and last > 1:
                pass
        elif u == "ء" and i == 0:
            out.append("أ")
        else:
            out.append(u)
    text = "".join(out)
    # Feminine endings: "maghribiya" -> "مغربية", "3arbia" -> "عربية".
    if len(text) > 3 and (text.endswith("يا") or text.endswith("ييا")):
        text = re.sub(r"يي?ا$", "ية", text)
    return text


def _strip_al(arabic):
    if arabic and arabic.startswith("ال"):
        return arabic[2:]
    return arabic


def _word_to_arabic(word, g_letter):
    low = word.lower()
    if low in _EXACT:
        return _EXACT[low]
    # Article written as a doubled sun letter: "nnas" -> "الناس", "ddar" -> "الدار".
    if len(low) > 3 and low[0] == low[1] and low[0] in _SUN:
        rest = low[1:]
        return "ال" + (_strip_al(_lookup(rest)) or _spell(rest, g_letter))
    found = _lookup(low)
    if found:
        return found
    # Preposition + doubled sun letter: "fddar" -> "فالدار".
    if len(low) > 4 and low[0] in "fbw" and low[1] == low[2] and low[1] in _SUN:
        rest = low[2:]
        prep = {"f": "ف", "b": "ب", "w": "و"}[low[0]]
        return prep + "ال" + (_strip_al(_lookup(rest)) or _spell(rest, g_letter))
    # "dlflous" -> "د الفلوس" ("of the money").
    if len(low) > 4 and low.startswith("dl") and low[2] not in "aeiouy":
        rest = low[2:]
        return "د ال" + (_strip_al(_lookup(rest)) or _spell(rest, g_letter))
    # Article and joined prepositions: "lmdrasa", "flmaghrib", "bl3ani".
    for prefix, arabic in _ARTICLE_PREFIXES:
        rest = low[len(prefix):]
        if low.startswith(prefix) and len(rest) > 2 and rest[0] not in "aeiouy":
            known = _lookup(rest)
            if known and known.startswith("ال"):
                known = known[2:]
            if known or prefix != "l" or len(rest) > 3:
                return arabic + (known or _spell(rest, g_letter))
    return _spell(low, g_letter)


_LATIN_TOKEN = re.compile(r"[A-Za-z0-9\u00C0-\u024F]+(?:['’][A-Za-z0-9\u00C0-\u024F]+)*'?")


def _is_latin_kept(token, keep_latin):
    if not keep_latin:
        return False
    low = token.lower()
    if low in LATIN_WORDS:
        return True
    if re.search(r"[éèêëçàâùûôîï]", low):
        return True
    return bool(re.search(r"(tion|eau|eux|ment|ique)$", low)) and len(low) > 5


def _chunk_to_arabic(chunk, keep_latin, g_letter):
    if _KEEP_CHUNK.search(chunk):
        return chunk

    def repl(m):
        token = m.group(0)
        if not _LATIN_LETTER.search(token):
            return token  # a plain number stays a number
        if _lookup(token) is None and _is_latin_kept(token, keep_latin):
            return token
        return _word_to_arabic(token, g_letter)

    return _LATIN_TOKEN.sub(repl, chunk)


def _arabic_punctuation(text):
    text = re.sub(r"(?<!\d),(?!\d)", "،", text)
    text = text.replace("?", "؟").replace(";", "؛")
    return text


def _phrases_to_arabic(line):
    """Replace known multi-word spellings such as "sm7 lia" before word rules."""
    words = line.split(" ")
    out = []
    i = 0
    while i < len(words):
        for parts, arabic in _PHRASES:
            n = len(parts)
            chunk = [re.sub(r"[^\w']", "", w.lower()) for w in words[i:i + n]]
            if chunk == parts:
                trail = re.sub(r"^[\w']+", "", words[i + n - 1])
                out.append(arabic + trail)
                i += n
                break
        else:
            out.append(words[i])
            i += 1
    return " ".join(out)


def to_arabic(text, keep_latin=True, punctuation=True, g_letter="ڭ"):
    """Convert Arabizi Darija to Arabic script.

    >>> to_arabic("3la slama, kifach dayr?")
    'على سلامة، كيفاش داير؟'

    keep_latin: leave French, English and tech words (``merci``, ``wifi``) in Latin letters.
    punctuation: turn ``,`` ``?`` ``;`` into ``،`` ``؟`` ``؛``.
    g_letter: letter used for the Moroccan "g" sound (``ڭ`` or ``گ``).
    """
    lines = []
    for line in text.split("\n"):
        if _SRT_TIME.match(line) or line.strip().isdigit():
            lines.append(line)  # subtitle timing and index lines stay as they are
            continue
        line = _phrases_to_arabic(line)
        parts = re.split(r"(\s+)", line)
        line = "".join(
            p if p.isspace() or not p else _chunk_to_arabic(p, keep_latin, g_letter)
            for p in parts
        )
        if g_letter != "ڭ":
            line = line.replace("ڭ", g_letter)
        if punctuation:
            line = _arabic_punctuation(line)
        lines.append(line)
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Arabic -> Arabizi
# --------------------------------------------------------------------------

_AR_LETTERS = {
    "ب": "b", "ت": "t", "ث": "t", "ج": "j", "ح": "7", "خ": "kh", "د": "d", "ذ": "d",
    "ر": "r", "ز": "z", "س": "s", "ش": "ch", "ص": "s", "ض": "d", "ط": "t", "ظ": "d",
    "ع": "3", "غ": "gh", "ف": "f", "ق": "9", "ك": "k", "ل": "l", "م": "m", "ن": "n",
    "ه": "h", "ء": "2", "ئ": "2", "ؤ": "2", "ڭ": "g", "گ": "g", "ݣ": "g", "ڤ": "v",
    "پ": "p", "چ": "tch", "ک": "k", "ی": "i",
}
_AR_SUN = set("تثدذرزسشصضطظلن")
_AR_LONG = set("اويى")
_AR_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def _known(arabic, ch, q):
    latin = _TO_LATIN.get(arabic)
    if latin is None:
        return None
    if ch != "ch":
        latin = latin.replace("ch", ch)
    if q != "9":
        latin = latin.replace("9", q)
    return latin


def _ar_word(word, ch, q):
    known = _known(word, ch, q)
    if known:
        return known
    for prefix, prep in (("فال", "f"), ("بال", "b"), ("وال", "w"), ("لل", "l"), ("ال", "")):
        rest = word[len(prefix):]
        if word.startswith(prefix) and len(rest) > 1:
            known = _known("ال" + rest, ch, q)
            if known:
                return prep + known
            if rest[0] in _AR_SUN and rest[0] != "ل":
                article = _ar_letter(rest[0], ch, q)
            else:
                article = "l"
            return prep + article + (_known(rest, ch, q) or _ar_spell(rest, ch, q))
    return _ar_spell(word, ch, q)


def _ar_spell(word, ch, q):
    out = []
    n = len(word)
    for i, c in enumerate(word):
        prev = word[i - 1] if i else ""
        nxt = word[i + 1] if i + 1 < n else ""
        if c in "اأآ":
            out.append("a")
        elif c == "إ":
            out.append("i")
        elif c in "ىة":
            out.append("a")
        elif c == "و":
            if i == 0 or nxt in _AR_LONG or prev in "اآ":
                out.append("w")
            else:
                out.append("ou")
        elif c == "ي":
            if i == 0 or (nxt and nxt in "اوى") or prev in "او":
                out.append("y")
            else:
                out.append("i")
        else:
            out.append(_ar_letter(c, ch, q))
    return "".join(out)


def _ar_letter(c, ch, q):
    latin = _AR_LETTERS.get(c, c)
    if latin == "ch":
        return ch
    if latin == "9":
        return q
    return latin


_AR_WORD = re.compile(r"[\u0621-\u064A\u066E-\u06D3\u06FA-\u06FF]+")


def to_arabizi(text, ch="ch", q="9"):
    """Convert Darija written in Arabic script to Arabizi.

    >>> to_arabizi("على سلامة، كيفاش داير؟")
    '3la slama, kifach dayr?'

    ch: spelling for ش (``ch``, ``sh`` or ``x``).
    q: spelling for ق (``9`` or ``q``).
    """
    text = _TASHKEEL.sub("", text).translate(_AR_DIGITS)
    for arabic, latin in _AR_PHRASES:
        latin = _known(arabic, ch, q)
        text = re.sub(r"(?<![\u0621-\u064A])" + re.escape(arabic) + r"(?![\u0621-\u064A])",
                      latin, text)
    text = _AR_WORD.sub(lambda m: _ar_word(m.group(0), ch, q), text)
    return text.replace("،", ",").replace("؟", "?").replace("؛", ";")


def convert(text, to=None, **options):
    """Convert in the direction the text needs, or to ``to`` ("arabic" or "arabizi")."""
    target = to or ("arabizi" if detect(text) == "arabic" else "arabic")
    if target in ("arabic", "ar"):
        return to_arabic(text, **options)
    if target in ("arabizi", "latin", "lat"):
        return to_arabizi(text, **options)
    raise ValueError("to must be 'arabic' or 'arabizi'")
