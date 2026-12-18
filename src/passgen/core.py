"""Core password logic. No GUI imports here, so it is easy to test and reuse."""

from __future__ import annotations

import math
import secrets
import string
from dataclasses import dataclass
from typing import Tuple

SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>?"
AMBIGUOUS = "O0oIl1|"
MIN_LENGTH = 4
MAX_LENGTH = 64


@dataclass(frozen=True)
class Options:
    length: int = 16
    upper: bool = True
    lower: bool = True
    digits: bool = True
    symbols: bool = True
    exclude_ambiguous: bool = False


@dataclass(frozen=True)
class GeneratedPassword:
    password: str
    pool_size: int

    @property
    def entropy_bits(self) -> float:
        return len(self.password) * math.log2(self.pool_size) if self.pool_size > 1 else 0.0


def _build_pools(opts: Options) -> list[str]:
    pools = []
    if opts.upper:
        pools.append(string.ascii_uppercase)
    if opts.lower:
        pools.append(string.ascii_lowercase)
    if opts.digits:
        pools.append(string.digits)
    if opts.symbols:
        pools.append(SYMBOLS)
    if opts.exclude_ambiguous:
        pools = ["".join(c for c in p if c not in AMBIGUOUS) for p in pools]
    return [p for p in pools if p]


def generate(opts: Options = Options()) -> GeneratedPassword:
    """Generate a password using a cryptographically secure source."""
    if not MIN_LENGTH <= opts.length <= MAX_LENGTH:
        raise ValueError(f"Length must be between {MIN_LENGTH} and {MAX_LENGTH}.")
    pools = _build_pools(opts)
    if not pools:
        raise ValueError("Select at least one character type.")
    if opts.length < len(pools):
        raise ValueError("Length is too short for the selected character types.")

    # At least one character from every selected pool
    chars = [secrets.choice(p) for p in pools]
    combined = "".join(pools)
    chars += [secrets.choice(combined) for _ in range(opts.length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return GeneratedPassword("".join(chars), len(set(combined)))


def strength_label(entropy_bits: float) -> Tuple[str, int]:
    """Map entropy (bits) to a (label, 0-100 score) pair."""
    if entropy_bits < 40:
        return "Weak", 25
    if entropy_bits < 60:
        return "Fair", 50
    if entropy_bits < 80:
        return "Good", 75
    return "Strong", 100
