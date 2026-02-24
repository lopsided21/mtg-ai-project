"""Core package for MTG deck insights."""

from .analytics import compute_deck_statistics
from .parser import Deck, parse_decklist
from .recommendations import generate_recommendations

__all__ = [
    "Deck",
    "parse_decklist",
    "compute_deck_statistics",
    "generate_recommendations",
]
