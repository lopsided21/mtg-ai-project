# MTG Deck Insights Dashboard

An interactive tool that parses a Magic: The Gathering decklist and generates:

- **Statistical analysis** (mana curve, color distribution, card type mix, land/spell ratios)
- **Rule-based deck guidance** ("AI-style" suggestions) for improving consistency
- **A visual dashboard** built with Streamlit

## Features

- Paste decklists in common text format (`4 Lightning Bolt`)
- Supports optional `Sideboard` sections
- Pulls card metadata from Scryfall to power analysis
- Caches card lookups to reduce repeated API calls
- Generates actionable recommendations for:
  - land counts
  - mana curve shape
  - sideboard size
  - color consistency

## What "AI-style guidance" means here

In this MVP, **AI-style guidance does not mean a trained ML model**. It means
the app produces natural-language recommendations using deterministic heuristics
applied to the computed deck statistics. For example:

- If land ratio is too low/high, suggest adjusting lands.
- If average nonland mana value is high, suggest more 1-2 mana plays.
- If sideboard size is not 15, flag common constructed-format constraints.

This keeps recommendations transparent and predictable. A future version can add
true model-based recommendations (e.g., matchup-aware suggestions, card
replacement ranking, metagame-conditioned tuning) while retaining this baseline.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL shown by Streamlit.

## Decklist format

```text
4 Lightning Bolt
4 Monastery Swiftspear
4 Lava Spike
20 Mountain

Sideboard
3 Smash to Smithereens
2 Roiling Vortex
```

## Running tests

```bash
pytest
```

## Project structure

- `app.py` — Streamlit dashboard
- `mtg_insights/parser.py` — decklist parser
- `mtg_insights/scryfall.py` — card metadata client
- `mtg_insights/analytics.py` — statistical computations
- `mtg_insights/recommendations.py` — recommendation engine
- `tests/` — parser and analytics tests
