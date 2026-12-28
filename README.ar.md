<div align="center" dir="rtl">

# darija-arabizi

**حوّل الدارجة المغربية بين الحروف اللاتينية والحروف العربية، في الاتجاهين.**

`3la slama, kifach dayr?` ⇄ `على سلامة، كيفاش داير؟`

[English](README.md) · [العربية](README.ar.md)

</div>

<div dir="rtl">

ملايين المغاربة كيكتبو الدارجة بالحروف اللاتينية والأرقام (`3` = ع، `7` = ح، `9` = ق). هاد الكتابة صعيب تقلب فيها، ولا تقراها بصوت، ولا تديرها ترجمة على فيديو. **darija-arabizi** كيحولها لكتابة عربية نقية، وكيرجعها كيف كانت، بقواعد مغربية.

## قبل / بعد

| بالحروف اللاتينية | بالحروف العربية |
|---|---|
| `salam khoya, wach labas?` | سلام خويا، واش لاباس؟ |
| `3la slama, kifach dayr?` | على سلامة، كيفاش داير؟ |
| `kanbghik bzaf a 7bibti` | كنبغيك بزاف آ حبيبتي |
| `xno bghiti? ga3 drari mchaw` | شنو بغيتي؟ ڭاع دراري مشاو |
| `rani fddar, aji daba` | راني فالدار، أجي دابا |
| `l7amdolillah 3la kolchi` | الحمد لله على كلشي |

## علاش مختلف

- **مصنوع للدارجة المغربية**: `9` = ق، `x` = ش، `ga3` = ڭاع، `nnas` = الناس، `fddar` = فالدار، و`kan`/`kat` ديال الأفعال.
- **كيفهم الكتابات المختلفة**: `mzyan` و`mezyan` و`mzian` كاملين كيعطيو مزيان.
- **فالاتجاهين**: من العربية للاتينية حتى هي، وتختار `ch` ولا `sh` ولا `x` للشين.
- **كيخلي الكلمات الفرنسية والروابط والهاشتاغات والأرقام** كيف هوما.
- **كيخدم على ملفات الترجمة `.srt`** وما كيقيسش التوقيت.
- **بلا حتى مكتبة إضافية**، بايثون 3.10 ولا أحدث.

## التثبيت

</div>

```bash
pip install git+https://github.com/Joseph-Yeen/darija-arabizi
```

<div dir="rtl">

## الاستعمال

</div>

```bash
darija "3la slama, kifach dayr?"
# على سلامة، كيفاش داير؟

darija "واش نتا مزيان؟"
# wach nta mzyan?

darija -f captions.srt -o captions-ar.srt
```

```python
from darija_arabizi import to_arabic, to_arabizi

to_arabic("wach labas?")     # 'واش لاباس؟'
to_arabizi("كيفاش داير؟")    # 'kifach dayr?'
```

<div dir="rtl">

## عاون باش يتحسن

الدارجة ما عندهاش كتابة وحدة، داكشي علاش لائحة الكلمات هي الأساس. زيد الكلمات والكتابات اللي كتستعمل فالملف [`_words.py`](src/darija_arabizi/_words.py) وصيفط pull request.

إلا عجبك المشروع، **عطيه ⭐** باش يوصل لناس كثر.

## الترخيص

MIT © يوسف الكبوس ([Yeentech](https://atteqni.com))

</div>
