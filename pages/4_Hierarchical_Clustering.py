import streamlit as st

from utils.clustering import (
    perform_hierarchical_clustering
)

st.title("🌳 Hierarchical Clustering")

if "cleaned_data" not in st.session_state:
    st.warning(
        "Please preprocess the data first."
    )
    st.stop()

df = st.session_state["cleaned_data"]

clusters = st.slider(
    "Select Number of Clusters",
    min_value=2,
    max_value=6,
    value=4
)

if st.button("Run Clustering"):

    clustered_df, scaled_data = (
        perform_hierarchical_clustering(
            df,
            n_clusters=clusters
        )
    )

    st.session_state["clustered_data"] = clustered_df

    st.session_state["scaled_data"] = scaled_data

    st.success(
        "Hierarchical Clustering Completed"
    )

    st.dataframe(clustered_df.head())