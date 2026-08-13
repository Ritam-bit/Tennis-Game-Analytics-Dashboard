import streamlit as st
import pandas as pd

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Home",
    page_icon="🎾",
    layout="wide"
)

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("csv_data/competitor_master.csv")

# -----------------------------
# Dashboard Title
# -----------------------------
st.title("🎾 Tennis Game Analytics Dashboard")

st.markdown("""
Welcome to the **Tennis Game Analytics Dashboard**.

This dashboard helps analyze:

- 🎾 Tennis Players
- 🌍 Countries
- 🏆 Rankings
- 📈 Points
- 🔄 Ranking Movement
- 🥇 Leaderboards
""")

st.divider()

# -----------------------------
# KPIs
# -----------------------------
total_players = len(df)
total_countries = df["Country"].nunique()
highest_points = df["Points"].max()
best_rank = df["Rank"].min()

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("👤 Total Players", total_players)

with c2:
    st.metric("🌍 Countries", total_countries)

with c3:
    st.metric("🏆 Highest Points", f"{highest_points:,}")

with c4:
    st.metric("🥇 Best Rank", best_rank)

st.divider()

# -----------------------------
# Dataset Preview
# -----------------------------
st.subheader("📋 Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)

st.divider()

