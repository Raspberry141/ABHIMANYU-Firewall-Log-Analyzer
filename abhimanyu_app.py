import streamlit as st
import pandas as pd

st.title("🌀 ABHIMANYU - Firewall Log Analyzer")

uploaded_file = st.file_uploader("Upload Firewall CSV Log", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Firewall Event Summary", df["Action"].value_counts())
    st.write("Blocked IPs", df[df["Action"] == "DROP"]["SourceIP"].unique())