import streamlit as st
import pandas as pd

st.set_page_config(page_title="Competitor Details", layout="wide")

st.title("👤 Competitor Details")

# Load dataset
df = pd.read_csv("csv_data/competitor_master.csv")

# Dropdown
player = st.selectbox(
    "Select Competitor",
    sorted(df["Name"].unique())
)

# Get selected row
details = df[df["Name"] == player].iloc[0]

col1, col2 = st.columns(2)

with col1:
    st.metric("🏆 Rank", details["Rank"])
    st.metric("⭐ Points", details["Points"])
    st.metric("🌍 Country", details["Country"])

with col2:
    st.metric("📈 Movement", details["Movement"])
    st.metric("🎾 Competitions", details["Competitions_Played"])
    st.metric("🚹 Gender", details["Gender"])

st.divider()

st.subheader("Full Information")

st.dataframe(details.to_frame().T)