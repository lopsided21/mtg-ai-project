from mtg_insights.analytics import compute_deck_statistics
from mtg_insights.parser import parse_decklist
from mtg_insights.scryfall import CardProfile


def test_compute_stats_basic():
    deck = parse_decklist(
        """
        4 Lightning Bolt
        4 Monastery Swiftspear
        20 Mountain
        """
    )

    profiles = {
        "Lightning Bolt": CardProfile(
            name="Lightning Bolt", type_line="Instant", colors=["R"], cmc=1.0
        ),
        "Monastery Swiftspear": CardProfile(
            name="Monastery Swiftspear", type_line="Creature — Human Monk", colors=["R"], cmc=1.0
        ),
        "Mountain": CardProfile(name="Mountain", type_line="Basic Land — Mountain", colors=[], cmc=0.0),
    }

    stats = compute_deck_statistics(deck, profiles)

    assert stats["deck_size"] == 28
    assert stats["land_count"] == 20
    assert stats["spell_count"] == 8
    assert stats["mana_curve"][1] == 8
    assert stats["avg_nonland_cmc"] == 1.0
