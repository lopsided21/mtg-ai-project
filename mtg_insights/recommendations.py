from __future__ import annotations

from typing import Any, Dict, List


def generate_recommendations(stats: Dict[str, Any]) -> List[str]:
    recommendations: List[str] = []

    deck_size = stats["deck_size"]
    land_ratio = stats["land_ratio"]
    avg_cmc = stats["avg_nonland_cmc"]
    sideboard_size = stats["sideboard_size"]
    colors = stats["color_distribution"]
    mana_curve = stats["mana_curve"]

    if deck_size < 60:
        recommendations.append(
            "Main deck is below 60 cards. Add cards to reach at least 60 for constructed formats."
        )
    elif deck_size > 60:
        recommendations.append(
            "Main deck is above 60 cards. Trim toward 60 for better consistency."
        )

    if land_ratio < 0.33:
        recommendations.append(
            "Land count looks low. Consider adding 1-3 lands to reduce mana screw risk."
        )
    elif land_ratio > 0.45:
        recommendations.append(
            "Land count looks high. Consider cutting 1-3 lands if flooding is an issue."
        )

    if avg_cmc > 3.2:
        recommendations.append(
            "Average spell mana value is high. Add more 1-2 mana plays for smoother starts."
        )

    if sideboard_size and sideboard_size != 15:
        recommendations.append(
            "Sideboard is not 15 cards. Many formats cap sideboards at exactly 15 cards."
        )

    if len(colors) >= 3 and mana_curve.get(1, 0) + mana_curve.get(2, 0) < 12:
        recommendations.append(
            "Multi-color deck with few early plays. Consider more low-cost spells/fixing for consistency."
        )

    if not recommendations:
        recommendations.append(
            "Deck ratios look balanced. Next step: tune for your expected metagame and matchup plans."
        )

    return recommendations
