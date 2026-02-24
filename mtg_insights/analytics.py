from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any, Dict

from .parser import Deck
from .scryfall import CardProfile


def compute_deck_statistics(deck: Deck, profiles: Dict[str, CardProfile]) -> Dict[str, Any]:
    color_counts: Counter[str] = Counter()
    type_counts: Counter[str] = Counter()
    mana_curve: dict[int, int] = defaultdict(int)

    land_cards = 0
    nonland_cards = 0
    nonland_cmc_weighted_sum = 0.0

    for card_name, copies in deck.maindeck.items():
        profile = profiles[card_name]

        primary_type = profile.type_line.split("—")[0].strip()
        type_counts[primary_type] += copies

        if profile.is_land:
            land_cards += copies
        else:
            nonland_cards += copies
            rounded_cmc = int(round(profile.cmc))
            mana_curve[rounded_cmc] += copies
            nonland_cmc_weighted_sum += profile.cmc * copies

        for color in profile.colors:
            color_counts[color] += copies

    avg_nonland_cmc = (
        nonland_cmc_weighted_sum / nonland_cards if nonland_cards else 0.0
    )

    return {
        "deck_size": deck.total_maindeck_cards,
        "sideboard_size": deck.total_sideboard_cards,
        "land_count": land_cards,
        "spell_count": nonland_cards,
        "land_ratio": land_cards / deck.total_maindeck_cards if deck.total_maindeck_cards else 0,
        "avg_nonland_cmc": round(avg_nonland_cmc, 2),
        "mana_curve": dict(sorted(mana_curve.items())),
        "color_distribution": dict(color_counts),
        "type_distribution": dict(type_counts),
    }
