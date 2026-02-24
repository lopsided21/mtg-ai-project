from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict
import re

LINE_PATTERN = re.compile(r"^(?P<count>\d+)\s+(?P<name>.+?)\s*$")


@dataclass
class Deck:
    maindeck: Dict[str, int] = field(default_factory=dict)
    sideboard: Dict[str, int] = field(default_factory=dict)

    @property
    def total_maindeck_cards(self) -> int:
        return sum(self.maindeck.values())

    @property
    def total_sideboard_cards(self) -> int:
        return sum(self.sideboard.values())


def parse_decklist(decklist_text: str) -> Deck:
    """Parse a plaintext decklist into maindeck and sideboard maps.

    Supported input examples:
    - "4 Lightning Bolt"
    - "Sideboard" marker line (case-insensitive)
    - Blank lines and comments starting with '#'
    """
    deck = Deck()
    target = deck.maindeck

    for raw_line in decklist_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        if line.lower().startswith("sideboard"):
            target = deck.sideboard
            continue

        match = LINE_PATTERN.match(line)
        if not match:
            raise ValueError(
                f"Unable to parse line '{raw_line}'. Expected format like '4 Lightning Bolt'."
            )

        count = int(match.group("count"))
        name = match.group("name")
        target[name] = target.get(name, 0) + count

    return deck
