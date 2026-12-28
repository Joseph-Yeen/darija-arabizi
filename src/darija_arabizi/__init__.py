"""darija-arabizi: convert Moroccan Darija between Arabizi and Arabic script.

>>> from darija_arabizi import to_arabic, to_arabizi
>>> to_arabic("3la slama")
'على سلامة'
>>> to_arabizi("كيفاش داير؟")
'kifach dayr?'
"""

from .core import convert, detect, to_arabic, to_arabizi, word_key

__version__ = "0.1.0"
__all__ = ["to_arabic", "to_arabizi", "convert", "detect", "word_key", "__version__"]
