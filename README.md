# Saudi Arabia AI Statistics 2026 Explorer

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://saudi-ai-statistics-explorer.streamlit.app)

A Streamlit app for exploring 19 headline indicators on artificial intelligence in Saudi Arabia, compiled by SaudiWe from official Saudi sources including SDAIA, GASTAT and the Saudi Ministry of Commerce.

## Live app

- **Streamlit app:** [https://saudi-ai-statistics-explorer.streamlit.app](https://saudi-ai-statistics-explorer.streamlit.app)
- **Statistics portal:** [Saudi Arabia AI Statistics 2026 - SaudiWe](https://saudiwe.com/en/saudi-arabia-ai-statistics-2026/)
- **Dataset DOI:** [10.5281/zenodo.25190857](https://doi.org/10.5281/zenodo.25190857)

## What the app shows

- A searchable, source-filterable table of all 19 indicators, with a link back to each original source.
- Bar chart: the AI adoption gap - 84% know what AI is, 74% know real-world AI uses, and 33.1% of internet-using establishments use AI.
- Bar chart: commercial registrations - AI-related (24,693), cloud (7,362) and cybersecurity (11,274).
- Bar chart: government AI readiness - 90% of government bodies have an AI strategy and 97% are using or developing AI.
- A one-click download of the underlying CSV dataset.

## Dataset

`saudi-arabia-ai-statistics-2026.csv` contains one row per indicator with the columns `statistic`, `value`, `change`, `source`, `source_url` and `as_of`. The archived dataset is available at [https://doi.org/10.5281/zenodo.25190857](https://doi.org/10.5281/zenodo.25190857).

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Source

Compiled by SaudiWe (saudiwe.com). Full statistics, methodology and updates: [https://saudiwe.com/en/saudi-arabia-ai-statistics-2026/](https://saudiwe.com/en/saudi-arabia-ai-statistics-2026/)
