import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="Country Analysis", page_icon="🌍", layout="wide")

st.title("🌍 Country Wise Analysis")

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv("csv_data/competitor_master.csv")

# -----------------------------
# KPIs
# -----------------------------
total_countries = df["Country"].nunique()
total_competitors = len(df)

col1, col2 = st.columns(2)

with col1:
    st.metric("Countries Represented", total_countries)

with col2:
    st.metric("Total Competitors", total_competitors)

st.markdown("---")

# -----------------------------
# Country Statistics
# -----------------------------
country_stats = (
    df.groupby("Country")
      .agg(
          Total_Competitors=("Name", "count"),
          Average_Points=("Points", "mean")
      )
      .reset_index()
)

country_stats["Average_Points"] = country_stats["Average_Points"].round(2)

country_stats = country_stats.sort_values(
    by="Total_Competitors",
    ascending=False
)

st.subheader("📋 Country Statistics")

st.dataframe(
    country_stats,
    use_container_width=True,
    height=400
)

st.markdown("---")

# -----------------------------
# Top 10 Countries
# -----------------------------
st.subheader("🏆 Top 10 Countries by Number of Competitors")

top10 = country_stats.head(10)

fig = px.bar(
    top10,
    x="Country",
    y="Total_Competitors",
    text="Total_Competitors",
    color="Total_Competitors",
    color_continuous_scale="Blues",
)

fig.update_traces(textposition="outside")

fig.update_layout(
    template="plotly_dark",
    title="Top 10 Countries by Number of Competitors",
    title_x=0.5,
    xaxis_title="Country",
    yaxis_title="Competitors",
    height=550,
    showlegend=False
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# -----------------------------
# Average Points Chart
# -----------------------------
st.subheader("⭐ Top 10 Countries by Average Points")

top_points = (
    country_stats
    .sort_values("Average_Points", ascending=False)
    .head(10)
)

fig2 = px.bar(
    top_points,
    x="Country",
    y="Average_Points",
    text="Average_Points",
    color="Average_Points",
    color_continuous_scale="Viridis",
)

fig2.update_traces(texttemplate="%{text:.0f}")

fig2.update_layout(
    template="plotly_dark",
    title="Top 10 Countries by Average Points",
    title_x=0.5,
    xaxis_title="Country",
    yaxis_title="Average Points",
    height=550,
    showlegend=False
)

st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# -----------------------------
# Pie Chart
# -----------------------------
st.subheader("🥧 Competitor Distribution (Top 10 Countries)")

fig3 = px.pie(
    top10,
    values="Total_Competitors",
    names="Country",
    hole=0.45
)

fig3.update_layout(
    template="plotly_dark",
    height=600
)

st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")

# -----------------------------
# Search Country
# -----------------------------
st.subheader("🔍 Search Country")

country = st.selectbox(
    "Select Country",
    sorted(df["Country"].dropna().unique())
)

filtered = df[df["Country"] == country]

st.success(f"Total Competitors : {len(filtered)}")

st.dataframe(
    filtered,
    use_container_width=True,
    height=350
)