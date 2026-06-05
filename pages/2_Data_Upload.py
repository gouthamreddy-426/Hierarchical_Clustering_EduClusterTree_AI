import streamlit as st

from utils.data_loader import load_data

st.title("📂 Data Upload")

uploaded_file = st.file_uploader(
    "Upload Student Dataset",
    type=["csv"]
)

if uploaded_file:

    df = load_data(uploaded_file)

    st.session_state["data"] = df

    st.success("Dataset Uploaded Successfully")

    st.dataframe(df.head())

    st.write("Shape:", df.shape)