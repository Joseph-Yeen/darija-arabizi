<div align="center">

# darija-arabizi

**Convert Moroccan Darija between Arabizi and Arabic script, both ways.**

`3la slama, kifach dayr?` ⇄ `على سلامة، كيفاش داير؟`

[![tests](https://github.com/Joseph-Yeen/darija-arabizi/actions/workflows/tests.yml/badge.svg)](https://github.com/Joseph-Yeen/darija-arabizi/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/Joseph-Yeen/darija-arabizi?style=social)](https://github.com/Joseph-Yeen/darija-arabizi/stargazers)

[English](README.md) · [العربية](README.ar.md)

</div>

Millions of Moroccans write Darija with Latin letters and digits (`3` = ع, `7` = ح, `9` = ق). That text is hard to search, read aloud, subtitle or feed to Arabic tools. **darija-arabizi** turns it into clean Arabic script, and back again, with Moroccan rules built in.

## Before / after

| Arabizi | Arabic script |
|---|---|
| `salam khoya, wach labas?` | سلام خويا، واش لاباس؟ |
| `3la slama, kifach dayr?` | على سلامة، كيفاش داير؟ |
| `kanbghik bzaf a 7bibti` | كنبغيك بزاف آ حبيبتي |
| `xno bghiti? ga3 drari mchaw` | شنو بغيتي؟ ڭاع دراري مشاو |
| `rani fddar, aji daba` | راني فالدار، أجي دابا |
| `merci 3la lwifi dyalek` | merci على الويفي ديالك |
| `l7amdolillah 3la kolchi` | الحمد لله على كلشي |

## Why it's different

- **Made for Moroccan Darija**, not Egyptian or Levantine Arabizi: `9` = ق, `x` = ش, `ga3` = ڭاع, `kan-`/`kat-` verb prefixes, `nnas` = الناس, `fddar` = فالدار.
- **Understands spelling variants**: `mzyan`, `mezyan`, `mzian` and `mzzyan` all give مزيان.
- **Both directions**: Arabic script to Arabizi too, with your style (`ch`, `sh` or `x` for ش, `9` or `q` for ق).
- **Keeps what should stay Latin**: French and tech words (`merci`, `wifi`), links, `@mentions`, `#hashtags` and numbers.
- **Subtitles ready**: converts `.srt` files and leaves the timing lines alone.
- **Zero dependencies**, pure Python 3.10+, one small file of words you can extend.

## Install

```bash
pip install git+https://github.com/Joseph-Yeen/darija-arabizi
```

## Command line

```bash
darija "3la slama, kifach dayr?"
# على سلامة، كيفاش داير؟

darija "واش نتا مزيان؟"
# wach nta mzyan?

darija -t latin --ch x "شنو بغيتي؟"
# xno bghiti?

darija -f captions.srt -o captions-ar.srt
```

The direction is picked from the input. Force it with `-t arabic` or `-t latin`.

## Python

```python
from darija_arabizi import to_arabic, to_arabizi, convert, detect

to_arabic("wach labas?")                 # 'واش لاباس؟'
to_arabizi("كيفاش داير؟")                # 'kifach dayr?'
to_arabizi("شنو قلتي", ch="x", q="q")    # 'xno qlti'
to_arabic("ga3", g_letter="گ")           # 'گاع'
to_arabic("merci", keep_latin=False)     # convert French words too
convert("kifach")                        # picks the direction for you
detect("3la slama")                      # 'arabizi'
```

## Digits and letters

| Arabizi | 2 | 3 | 3' | 5 | 6 | 7 | 8 | 9 | ch / sh / x | kh | gh | g |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arabic | ء | ع | غ | خ | ط | ح | ه | ق | ش | خ | غ | ڭ |

## Help it get better

Darija has no single spelling, so the word list is where the magic is. Add the spellings you and your friends really use to [`src/darija_arabizi/_words.py`](src/darija_arabizi/_words.py) and open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

If this saves you time, **give it a ⭐** so more people find it.

## Support the project

- ⭐ Star the repository
- 💖 [Sponsor on GitHub](https://github.com/sponsors/Joseph-Yeen)
- 🐛 [Report a wrong conversion](https://github.com/Joseph-Yeen/darija-arabizi/issues)

## License

MIT © Youssef EL KEBOUS ([Yeentech](https://atteqni.com))
