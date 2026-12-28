# Contributing

The easiest and most useful contribution is **words**.

1. Open [`src/darija_arabizi/_words.py`](src/darija_arabizi/_words.py).
2. Add a line `("arabic", ["main spelling", "other spelling", ...])`, or add spellings to an existing word. The first spelling is used when converting back to Arabizi.
3. Run the tests: `python -m unittest discover -s tests`
4. Open a pull request.

Found a wrong conversion? Open an issue with the input, what you got and what you expected.
