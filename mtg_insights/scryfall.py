from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Dict
from urllib.parse import urlencode
from urllib.request import urlopen
import json


SCRYFALL_NAMED_ENDPOINT = "https://api.scryfall.com/cards/named"


@dataclass
class CardProfile:
    name: str
    type_line: str
    colors: list[str]
    cmc: float

    @property
    def is_land(self) -> bool:
        return "Land" in self.type_line


@lru_cache(maxsize=1024)
def fetch_card_profile(card_name: str) -> CardProfile:
    """Fetch card profile data from Scryfall named endpoint."""
    query = urlencode({"exact": card_name})
    with urlopen(f"{SCRYFALL_NAMED_ENDPOINT}?{query}", timeout=10) as response:
        payload = response.read().decode("utf-8")

    data: Dict[str, Any] = json.loads(payload)
    if data.get("object") == "error":
        raise ValueError(f"Scryfall lookup failed for '{card_name}': {data.get('details', 'unknown error')}")

    return CardProfile(
        name=data["name"],
        type_line=data.get("type_line", "Unknown"),
        colors=data.get("colors", []),
        cmc=float(data.get("cmc", 0.0)),
    )
