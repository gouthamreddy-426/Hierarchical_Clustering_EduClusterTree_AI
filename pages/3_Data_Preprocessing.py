import streamlit as st

from utils.preprocessing import clean_data

st.title("🧹 Data Preprocessing")

if "data" not in st.session_state:
    st.warning("Upload dataset first.")
    st.stop()

df = st.session_state["data"]

if st.button("Clean Dataset"):

    cleaned_df = clean_data(df)

    st.session_state["cleaned_data"] = cleaned_df

    st.success("Dataset Cleaned Successfully")

    st.dataframe(cleaned_df.head())

    st.write("Rows:", cleaned_df.shape[0])
    st.write("Columns:", cleaned_df.shape[1])