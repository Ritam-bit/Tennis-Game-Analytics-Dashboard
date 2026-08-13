import streamlit as st
import pandas as pd

st.set_page_config(page_title="Search Competitor", layout="wide")

st.title("🔍 Search Competitor")

# Load data
df = pd.read_csv("csv_data/competitor_master.csv")

# Search box
search = st.text_input("Enter Competitor Name")

if search:
    result = df[df["Name"].str.contains(search, case=False, na=False)]

    if len(result) > 0:
        st.success(f"{len(result)} Competitor(s) Found")
        st.dataframe(result)
    else:
        st.error("No competitor found.")

else:
    st.info("Type a competitor name to search.")