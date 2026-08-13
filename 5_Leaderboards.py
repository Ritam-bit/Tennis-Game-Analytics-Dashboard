import streamlit as st
import pandas as pd

st.set_page_config(page_title="Leaderboards", page_icon="🏆", layout="wide")

st.title("🏆 Leaderboards")

# Load data
df = pd.read_csv("csv_data/competitor_master.csv")

# Ensure numeric columns
df["Rank"] = pd.to_numeric(df["Rank"], errors="coerce")
df["Points"] = pd.to_numeric(df["Points"], errors="coerce")
df["Movement"] = pd.to_numeric(df["Movement"], errors="coerce")
df["Competitions_Played"] = pd.to_numeric(df["Competitions_Played"], errors="coerce")

# -------------------------------
# KPI Cards
# -------------------------------
c1, c2, c3 = st.columns(3)

with c1:
    st.metric("🥇 Highest Points", int(df["Points"].max()))

with c2:
    st.metric("🏆 Best Rank", int(df["Rank"].min()))

with c3:
    st.metric("📈 Biggest Movement", int(df["Movement"].max()))

st.markdown("---")

# -------------------------------
# Top Ranked Players
# -------------------------------
st.subheader("🥇 Top 10 Ranked Competitors")

top_rank = df.sort_values("Rank").head(10)

st.dataframe(
    top_rank[
        ["Rank","Name","Country","Points","Competitions_Played"]
    ],
    use_container_width=True
)

st.markdown("---")

# -------------------------------
# Highest Points
# -------------------------------
st.subheader("⭐ Top 10 Highest Points")

top_points = df.sort_values("Points", ascending=False).head(10)

st.dataframe(
    top_points[
        ["Name","Country","Points","Rank"]
    ],
    use_container_width=True
)

st.markdown("---")

# -------------------------------
# Biggest Rank Movement
# -------------------------------
st.subheader("📈 Biggest Positive Movement")

movement = df.sort_values("Movement", ascending=False).head(10)

st.dataframe(
    movement[
        ["Name","Country","Movement","Rank"]
    ],
    use_container_width=True
)

st.markdown("---")

# -------------------------------
# Most Competitions Played
# -------------------------------
st.subheader("🎾 Most Competitions Played")

matches = df.sort_values("Competitions_Played", ascending=False).head(10)

st.dataframe(
    matches[
        ["Name","Country","Competitions_Played","Points"]
    ],
    use_container_width=True
)