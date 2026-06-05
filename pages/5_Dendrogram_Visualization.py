import streamlit as st

from utils.visualization import (
    create_dendrogram
)

st.title("🌲 Dendrogram Visualization")

if "scaled_data" not in st.session_state:
    st.warning(
        "Run Hierarchical Clustering first."
    )
    st.stop()

scaled_data = st.session_state[
    "scaled_data"
]

fig = create_dendrogram(
    scaled_data
)

st.pyplot(fig)