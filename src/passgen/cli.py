"""Command-line interface: `passgen-cli -l 20 --no-symbols`."""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .core import MAX_LENGTH, MIN_LENGTH, Options, generate, strength_label


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="passgen-cli", description="Generate secure passwords.")
    p.add_argument("-l", "--length", type=int, default=16, help=f"{MIN_LENGTH}-{MAX_LENGTH} (default 16)")
    p.add_argument("-n", "--count", type=int, default=1, help="how many passwords")
    p.add_argument("--no-upper", action="store_true")
    p.add_argument("--no-lower", action="store_true")
    p.add_argument("--no-digits", action="store_true")
    p.add_argument("--no-symbols", action="store_true")
    p.add_argument("--no-ambiguous", action="store_true", help="exclude O,0,l,1,I look-alikes")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    a = p.parse_args(argv)

    opts = Options(a.length, not a.no_upper, not a.no_lower, not a.no_digits,
                   not a.no_symbols, a.no_ambiguous)
    try:
        for _ in range(max(1, a.count)):
            result = generate(opts)
            label, _score = strength_label(result.entropy_bits)
            print(f"{result.password}  [{label}, {result.entropy_bits:.0f} bits]")
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
