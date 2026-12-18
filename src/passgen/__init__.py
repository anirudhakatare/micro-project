"""Passgen - a secure password generator with a Tkinter GUI and a CLI."""

from .core import Options, GeneratedPassword, generate, strength_label

__version__ = "1.0.0"
__all__ = ["Options", "GeneratedPassword", "generate", "strength_label", "__version__"]
