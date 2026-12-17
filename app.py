"""Saudi Arabia AI Statistics 2026 Explorer.

A small Streamlit app for exploring the 19 headline indicators compiled
by SaudiWe. The underlying dataset is archived on Zenodo with DOI
10.5281/zenodo.25190857.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

DATA_FILE = Path(__file__).parent / "saudi-arabia-ai-statistics-2026.csv"
PORTAL_URL = "https://saudiwe.com/en/saudi-arabia-ai-statistics-2026/"
DOI_URL = "https://doi.org/10.5281/zenodo.25190857"

st.set_page_config(
    page_title="Saudi Arabia AI Statistics 2026 Explorer",
    layout="wide",
)


@st.cache_data
def load_data() -> pd.DataFrame:
    return pd.read_csv(DATA_FILE)


df = load_data()


def value_for(statistic: str) -> float:
    rows = df.loc[df["statistic"] == statistic, "value"]
    return float(rows.iloc[0]) if not rows.empty else 0.0


st.title("Saudi Arabia AI Statistics 2026 Explorer")
st.markdown(
    "Explore 19 headline indicators on artificial intelligence in Saudi "
    "Arabia, compiled by SaudiWe from official Saudi sources including "
    "CST, SDAIA, GASTAT, the National Centre for AI and the Ministry of "
    "Commerce. Search the table, compare the charts and follow each "
    "indicator back to its original source."
)

metric_1, metric_2, metric_3 = st.columns(3)
metric_1.metric("Indicators", len(df))
metric_2.metric("Sources", int(df["source"].nunique()))
metric_3.metric(
    "AI-related registrations",
    f"{value_for('AI-related commercial registrations'):,.0f}",
)

st.header("Charts")

left, right = st.columns(2)

with left:
    st.subheader("The AI adoption gap (%)")
    adoption = pd.DataFrame(
        {
            "Share (%)": [
                value_for("Individuals who know what AI is (%)"),
                value_for("Individuals who know real-world AI uses (%)"),
                value_for(
                    "AI use among internet-using establishments (%)"
                ),
            ]
        },
        index=[
            "Know what AI is",
            "Know real-world AI uses",
            "Establishments using AI",
        ],
    )
    st.bar_chart(adoption)
    st.caption(
        "Awareness is high, but establishment-level adoption lags: "
        "84% know what AI is, 74% know real-world AI uses and "
        "33.1% of internet-using establishments use AI."
    )

with right:
    st.subheader("Commercial registrations by technology")
    registrations = pd.DataFrame(
        {
            "Registrations": [
                value_for("AI-related commercial registrations"),
                value_for("Cloud commercial registrations"),
                value_for("Cybersecurity commercial registrations"),
            ]
        },
        index=["AI-related", "Cloud", "Cybersecurity"],
    )
    st.bar_chart(registrations)
    st.caption(
        "AI-related commercial registrations (24,693) lead cloud "
        "(7,362) and cybersecurity (11,274) registrations."
    )

st.subheader("Government AI readiness (%)")
readiness = pd.DataFrame(
    {
        "Share (%)": [
            value_for("Government bodies with AI strategy (%)"),
            value_for(
                "Government bodies using/developing AI solutions (%)"
            ),
            value_for("ICT sector establishments using AI (%)"),
        ]
    },
    index=[
        "Government bodies with an AI strategy",
        "Government bodies using or developing AI",
        "ICT sector establishments using AI",
    ],
)
st.bar_chart(readiness)
st.caption(
    "90% of government bodies have an AI strategy and 97% are using "
    "or developing AI solutions, while 61.1% of ICT sector "
    "establishments use AI."
)

st.header("Explore the 19 indicators")

search = st.text_input(
    "Search the indicators",
    placeholder="Try 'registrations', 'CST' or 'training'...",
)
selected_sources = st.multiselect(
    "Filter by source",
    options=sorted(df["source"].unique()),
    default=sorted(df["source"].unique()),
)

filtered = df
if search:
    mask = filtered.astype(str).apply(
        lambda column: column.str.contains(search, case=False, na=False)
    ).any(axis=1)
    filtered = filtered[mask]
if selected_sources:
    filtered = filtered[filtered["source"].isin(selected_sources)]

st.caption(f"Showing {len(filtered)} of {len(df)} indicators")
st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True,
    column_config={
        "statistic": st.column_config.TextColumn(
            "Statistic", width="large"
        ),
        "value": st.column_config.NumberColumn("Value"),
        "change": st.column_config.TextColumn("Change"),
        "source": st.column_config.TextColumn("Source"),
        "source_url": st.column_config.LinkColumn(
            "Source link", display_text="Open source"
        ),
        "as_of": st.column_config.TextColumn("As of"),
    },
)

st.download_button(
    "Download the CSV dataset",
    data=DATA_FILE.read_bytes(),
    file_name=DATA_FILE.name,
    mime="text/csv",
)

st.markdown(
    f"**Source:** [Saudi Arabia AI Statistics 2026 - SaudiWe]"
    f"({PORTAL_URL}) | Dataset DOI: "
    f"[10.5281/zenodo.25190857]({DOI_URL})"
)

st.divider()
st.markdown("Compiled by [SaudiWe (saudiwe.com)](https://saudiwe.com)")
