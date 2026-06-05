import streamlit as st

st.title("📊 Dashboard")

if "data" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["data"]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Students", len(df))

with col2:
    st.metric(
        "Average Attendance",
        f"{df['Attendance'].mean():.2f}%"
    )

with col3:
    st.metric(
        "Average Final Score",
        f"{df['Final_Score'].mean():.2f}"
    )

st.subheader("Dataset Preview")

st.dataframe(df.head())