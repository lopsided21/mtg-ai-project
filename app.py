from __future__ import annotations

import streamlit as st

from mtg_insights.analytics import compute_deck_statistics
from mtg_insights.parser import parse_decklist
from mtg_insights.recommendations import generate_recommendations
from mtg_insights.scryfall import fetch_card_profile

st.set_page_config(page_title="MTG Deck Insights", layout="wide")
st.title("🧠 MTG Deck Insights Dashboard")
st.caption("Paste a decklist to generate stats and AI-style recommendations.")
st.info(
    "In this MVP, AI-style recommendations are transparent rule-based heuristics "
    "derived from deck stats (not a trained ML model)."
)

sample = """4 Lightning Bolt
4 Monastery Swiftspear
4 Lava Spike
4 Rift Bolt
4 Skewer the Critics
4 Eidolon of the Great Revel
20 Mountain

Sideboard
3 Smash to Smithereens
2 Roiling Vortex
"""

decklist_input = st.text_area("Decklist", value=sample, height=280)

if st.button("Analyze deck"):
    try:
        deck = parse_decklist(decklist_input)

        all_cards = set(deck.maindeck) | set(deck.sideboard)
        profiles = {}

        with st.spinner("Fetching card metadata from Scryfall..."):
            for name in sorted(all_cards):
                profiles[name] = fetch_card_profile(name)

        stats = compute_deck_statistics(deck, profiles)
        recommendations = generate_recommendations(stats)

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Deck size", stats["deck_size"])
        m2.metric("Land count", stats["land_count"])
        m3.metric("Avg nonland MV", stats["avg_nonland_cmc"])
        m4.metric("Sideboard", stats["sideboard_size"])

        st.subheader("Mana curve")
        if stats["mana_curve"]:
            st.bar_chart(stats["mana_curve"])
        else:
            st.info("No nonland cards found for mana curve.")

        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Color distribution")
            if stats["color_distribution"]:
                st.bar_chart(stats["color_distribution"])
            else:
                st.info("No colored cards detected.")

        with c2:
            st.subheader("Type distribution")
            st.bar_chart(stats["type_distribution"])

        st.subheader("AI recommendations")
        for rec in recommendations:
            st.write(f"- {rec}")

    except Exception as exc:
        st.error(f"Could not analyze decklist: {exc}")
