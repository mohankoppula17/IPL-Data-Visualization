import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="IPL Data Visualization Dashboard",
    page_icon="🏏",
    layout="wide"
)

# ----------------------------
# Load Data
# ----------------------------
@st.cache_data
def load_data():
    return pd.read_csv("IPL.csv", low_memory=False)

df = load_data()

# ----------------------------
# Sidebar
# ----------------------------
st.sidebar.title("🏏 IPL Dashboard")

season = st.sidebar.selectbox(
    "Select Season",
    ["All"] + sorted(df["season"].dropna().unique().tolist())
)

team = st.sidebar.selectbox(
    "Select Batting Team",
    ["All"] + sorted(df["batting_team"].dropna().unique().tolist())
)

filtered = df.copy()

if season != "All":
    filtered = filtered[filtered["season"] == season]

if team != "All":
    filtered = filtered[filtered["batting_team"] == team]

# ----------------------------
# Title
# ----------------------------
st.title("🏏 IPL Data Visualization Dashboard")

st.markdown(
"""
Interactive IPL Dashboard built using **Python, Plotly and Streamlit**
"""
)

# ----------------------------
# KPI Cards
# ----------------------------
matches = filtered["match_id"].nunique()
teams = filtered["batting_team"].nunique()
players = filtered["batter"].nunique()
venues = filtered["venue"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Matches", matches)
c2.metric("Teams", teams)
c3.metric("Players", players)
c4.metric("Venues", venues)

st.divider()

# ----------------------------
# Chart 1
# ----------------------------
col1, col2 = st.columns(2)

with col1:

    season_df = (
        filtered[
            ["match_id", "season"]
        ]
        .drop_duplicates()
        .groupby("season")
        .size()
        .reset_index(name="Matches")
    )

    fig = px.bar(
        season_df,
        x="season",
        y="Matches",
        color="Matches",
        title="Matches Played by Season"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    toss = (
        filtered[
            ["match_id", "toss_decision"]
        ]
        .drop_duplicates()
    )

    fig = px.pie(
        toss,
        names="toss_decision",
        title="Toss Decision Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Chart 2
# ----------------------------
col3, col4 = st.columns(2)

with col3:

    runs = (
        filtered.groupby("batter")["runs_batter"]
        .sum()
        .reset_index()
        .sort_values("runs_batter", ascending=False)
        .head(10)
    )

    fig = px.bar(
        runs,
        x="batter",
        y="runs_batter",
        color="runs_batter",
        title="Top 10 Run Scorers"
    )

    st.plotly_chart(fig, use_container_width=True)

with col4:

    wickets = (
        filtered[
            filtered["bowler_wicket"] > 0
        ]
        .groupby("bowler")["bowler_wicket"]
        .sum()
        .reset_index()
        .sort_values("bowler_wicket", ascending=False)
        .head(10)
    )

    fig = px.bar(
        wickets,
        x="bowler",
        y="bowler_wicket",
        color="bowler_wicket",
        title="Top 10 Wicket Takers"
    )

    st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Chart 3
# ----------------------------
col5, col6 = st.columns(2)

with col5:

    venues = (
        filtered[
            ["match_id", "venue"]
        ]
        .drop_duplicates()
        .groupby("venue")
        .size()
        .reset_index(name="Matches")
        .sort_values("Matches", ascending=False)
        .head(10)
    )

    fig = px.bar(
        venues,
        x="venue",
        y="Matches",
        color="Matches",
        title="Top 10 Venues"
    )

    st.plotly_chart(fig, use_container_width=True)

with col6:

    city = (
        filtered[
            ["match_id", "city"]
        ]
        .drop_duplicates()
        .groupby("city")
        .size()
        .reset_index(name="Matches")
        .sort_values("Matches", ascending=False)
        .head(10)
    )

    fig = px.bar(
        city,
        x="city",
        y="Matches",
        color="Matches",
        title="Top 10 Host Cities"
    )

    st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Chart 4
# ----------------------------
team_runs = (
    filtered.groupby("batting_team")["runs_batter"]
    .sum()
    .reset_index()
    .sort_values("runs_batter", ascending=False)
)

fig = px.bar(
    team_runs,
    x="batting_team",
    y="runs_batter",
    color="runs_batter",
    title="Total Runs by Team"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Chart 5
# ----------------------------
over_runs = (
    filtered.groupby("over")["runs_total"]
    .sum()
    .reset_index()
)

fig = px.line(
    over_runs,
    x="over",
    y="runs_total",
    markers=True,
    title="Runs Scored by Over"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Footer
# ----------------------------
st.divider()

st.markdown(
"""
### About

**Course:** Data Visualization

**Dataset:** IPL Ball-by-Ball Dataset (2008–2025)

**Tools Used**
- Python
- Pandas
- Plotly
- Streamlit

Created by **Mohan Krishna Koppula**
"""
)