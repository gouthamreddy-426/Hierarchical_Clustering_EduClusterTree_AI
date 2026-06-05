import streamlit as st

st.set_page_config(
    page_title="EduClusterTree AI",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 EduClusterTree AI")
st.subheader("Student Performance Analysis using Hierarchical Clustering")

st.markdown("""
### Project Overview

This application helps educational institutions:

- Analyze student performance
- Discover student groups using Hierarchical Clustering
- Visualize cluster hierarchy using Dendrograms
- Identify High Performers and At-Risk Students
- Generate performance insights

### Workflow

1. Upload Dataset
2. Preprocess Data
3. Perform Hierarchical Clustering
4. Generate Dendrogram
5. Analyze Student Groups
6. Download Results
""")