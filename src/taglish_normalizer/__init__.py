"""Normalize and tag informal Tagalog-English (Taglish) text."""

from .core import Change, explain, normalize
from .tagger import tag, tag_word

__all__ = ["Change", "explain", "normalize", "tag", "tag_word"]
__version__ = "0.1.0"
