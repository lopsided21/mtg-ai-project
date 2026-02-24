from mtg_insights.parser import parse_decklist


def test_parse_with_sideboard():
    deck = parse_decklist(
        """
        4 Lightning Bolt
        20 Mountain

        Sideboard
        3 Smash to Smithereens
        """
    )

    assert deck.total_maindeck_cards == 24
    assert deck.total_sideboard_cards == 3
    assert deck.maindeck["Lightning Bolt"] == 4
    assert deck.sideboard["Smash to Smithereens"] == 3
