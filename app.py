
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="IPL Data Visualization Dashboard",
                   page_icon="🏏",
                   layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("IPL.csv", low_memory=False)

df = load_data()

# ---------------- Sidebar ----------------
st.sidebar.title("🏏 IPL Dashboard")
st.sidebar.markdown("### Filters")

season = st.sidebar.selectbox(
    "Season",
    ["All"] + sorted(df["season"].dropna().unique().tolist())
)

team = st.sidebar.selectbox(
    "Batting Team",
    ["All"] + sorted(df["batting_team"].dropna().unique().tolist())
)

venue_filter = st.sidebar.selectbox(
    "Venue",
    ["All"] + sorted(df["venue"].dropna().unique().tolist())
)

city_filter = st.sidebar.selectbox(
    "City",
    ["All"] + sorted(df["city"].dropna().unique().tolist())
)

filtered = df.copy()

if season != "All":
    filtered = filtered[filtered["season"] == season]
if team != "All":
    filtered = filtered[filtered["batting_team"] == team]
if venue_filter != "All":
    filtered = filtered[filtered["venue"] == venue_filter]
if city_filter != "All":
    filtered = filtered[filtered["city"] == city_filter]

st.sidebar.download_button(
    "📥 Download Filtered Data",
    filtered.to_csv(index=False),
    file_name="filtered_ipl_data.csv",
    mime="text/csv"
)

# ---------------- Header ----------------
st.title("🏏 IPL Data Visualization Dashboard")
st.markdown(
"""
### Interactive Analysis of IPL Ball-by-Ball Data (2008–2025)

Explore player, team, venue and season statistics using interactive charts.
"""
)

# ---------------- KPI ----------------
matches = filtered["match_id"].nunique()
teams = filtered["batting_team"].nunique()
players = filtered["batter"].nunique()
venues = filtered["venue"].nunique()

c1,c2,c3,c4 = st.columns(4)
c1.metric("🏏 Matches", matches)
c2.metric("👥 Teams", teams)
c3.metric("🧑‍🤝‍🧑 Players", players)
c4.metric("🏟 Venues", venues)

st.divider()

# -------- Chart 1 --------
left,right = st.columns(2)

with left:
    season_df=(filtered[["match_id","season"]]
               .drop_duplicates()
               .groupby("season")
               .size()
               .reset_index(name="Matches"))
    fig=px.bar(season_df,x="season",y="Matches",color="Matches",
               title="Matches Played by Season")
    st.plotly_chart(fig,use_container_width=True)
    if not season_df.empty:
        peak=season_df.loc[season_df["Matches"].idxmax()]
        st.info(f"📌 Insight: Season {peak['season']} hosted the highest number of matches ({int(peak['Matches'])}).")

with right:
    toss=filtered[["match_id","toss_decision"]].drop_duplicates()
    fig=px.pie(toss,names="toss_decision",title="Toss Decision Distribution")
    st.plotly_chart(fig,use_container_width=True)
    st.info("📌 Insight: Teams choose to field first more often than bat first.")

# -------- Chart 2 --------
left,right=st.columns(2)

with left:
    runs=(filtered.groupby("batter")["runs_batter"]
          .sum().reset_index()
          .sort_values("runs_batter",ascending=False).head(10))
    fig=px.bar(runs,x="batter",y="runs_batter",color="runs_batter",
               title="Top 10 Run Scorers")
    st.plotly_chart(fig,use_container_width=True)
    if not runs.empty:
        st.info(f"📌 Top scorer: {runs.iloc[0]['batter']} ({int(runs.iloc[0]['runs_batter'])} runs).")

with right:
    wickets=(filtered[filtered["bowler_wicket"]>0]
             .groupby("bowler")["bowler_wicket"]
             .sum().reset_index()
             .sort_values("bowler_wicket",ascending=False).head(10))
    fig=px.bar(wickets,x="bowler",y="bowler_wicket",color="bowler_wicket",
               title="Top 10 Wicket Takers")
    st.plotly_chart(fig,use_container_width=True)
    if not wickets.empty:
        st.info(f"📌 Leading wicket taker: {wickets.iloc[0]['bowler']} ({int(wickets.iloc[0]['bowler_wicket'])} wickets).")

# -------- Chart 3 --------
left,right=st.columns(2)

with left:
    venues_df=(filtered[["match_id","venue"]]
               .drop_duplicates()
               .groupby("venue").size()
               .reset_index(name="Matches")
               .sort_values("Matches",ascending=False).head(10))
    fig=px.bar(venues_df,x="venue",y="Matches",color="Matches",
               title="Top Venues")
    st.plotly_chart(fig,use_container_width=True)

with right:
    city_df=(filtered[["match_id","city"]]
             .drop_duplicates()
             .groupby("city").size()
             .reset_index(name="Matches")
             .sort_values("Matches",ascending=False).head(10))
    fig=px.bar(city_df,x="city",y="Matches",color="Matches",
               title="Top Host Cities")
    st.plotly_chart(fig,use_container_width=True)

# -------- Chart 4 --------
team_runs=(filtered.groupby("batting_team")["runs_batter"]
           .sum().reset_index()
           .sort_values("runs_batter",ascending=False))
fig=px.bar(team_runs,x="batting_team",y="runs_batter",
           color="runs_batter",title="Total Runs by Team")
st.plotly_chart(fig,use_container_width=True)

# -------- Chart 5 --------
over_runs=(filtered.groupby("over")["runs_total"]
           .sum().reset_index())
fig=px.line(over_runs,x="over",y="runs_total",
            markers=True,title="Runs Scored by Over")
st.plotly_chart(fig,use_container_width=True)

# -------- Data --------
with st.expander("📄 View Filtered Dataset"):
    st.dataframe(filtered.head(100),use_container_width=True)

st.divider()

st.markdown("""
### About This Dashboard

**Course:** Data Visualization

**Dataset:** IPL Ball-by-Ball Dataset (2008–2025)

**Technologies:** Python • Pandas • Plotly • Streamlit

**Developed By:** Mohan Krishna Koppula
""")
