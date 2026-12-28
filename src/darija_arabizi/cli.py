"""Command line: darija "3la slama"  ->  على سلامة"""

import argparse
import io
import sys

from . import __version__
from .core import convert


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="darija",
        description="Convert Moroccan Darija between Arabizi (3la slama) and Arabic script (على سلامة).",
    )
    parser.add_argument("text", nargs="*", help="text to convert (reads standard input when empty)")
    parser.add_argument("-t", "--to", choices=["arabic", "ar", "arabizi", "latin"],
                        help="target script (default: the opposite of the input)")
    parser.add_argument("-f", "--file", help="read this file (.txt or .srt) instead of text")
    parser.add_argument("-o", "--output", help="write the result to this file")
    parser.add_argument("--no-keep-latin", action="store_true",
                        help="also convert French/English words such as merci and wifi")
    parser.add_argument("--gaf", action="store_true", help="write the g sound as گ instead of ڭ")
    parser.add_argument("--ch", default="ch", choices=["ch", "sh", "x"], help="Arabizi spelling of ش")
    parser.add_argument("--q", default="9", choices=["9", "q"], help="Arabizi spelling of ق")
    parser.add_argument("-V", "--version", action="version", version="darija-arabizi " + __version__)
    args = parser.parse_args(argv)

    if args.file:
        with io.open(args.file, encoding="utf-8-sig") as fh:
            text = fh.read()
    elif args.text:
        text = " ".join(args.text)
    else:
        text = sys.stdin.read()

    target = {"ar": "arabic", "latin": "arabizi"}.get(args.to, args.to)
    if target is None:
        from .core import detect
        target = "arabizi" if detect(text) == "arabic" else "arabic"
    if target == "arabic":
        result = convert(text, to="arabic", keep_latin=not args.no_keep_latin,
                         g_letter="گ" if args.gaf else "ڭ")
    else:
        result = convert(text, to="arabizi", ch=args.ch, q=args.q)

    if args.output:
        with io.open(args.output, "w", encoding="utf-8") as fh:
            fh.write(result)
    else:
        out = sys.stdout
        if hasattr(out, "reconfigure"):
            out.reconfigure(encoding="utf-8")
        out.write(result if result.endswith("\n") else result + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
