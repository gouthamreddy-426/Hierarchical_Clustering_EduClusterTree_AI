import streamlit as st

st.title("💡 Performance Insights")

if "clustered_data" not in st.session_state:
    st.warning(
        "Run Hierarchical Clustering first."
    )
    st.stop()

df = st.session_state["clustered_data"]

summary = (
    df.groupby("Cluster")
    .agg({
        "Attendance": "mean",
        "Assignment_Score": "mean",
        "Quiz_Score": "mean",
        "Midterm_Score": "mean",
        "Final_Score": "mean"
    })
)

st.subheader("Cluster Summary")

st.dataframe(summary)

st.subheader("Student Group Analysis")

overall_final = df["Final_Score"].mean()

for cluster in summary.index:

    avg_score = summary.loc[
        cluster,
        "Final_Score"
    ]

    st.markdown(
        f"### Cluster {cluster}"
    )

    if avg_score >= 85:

        st.success(
            "High Performers → Advanced learning opportunities and leadership programs."
        )

    elif avg_score >= 70:

        st.info(
            "Good Performers → Regular mentoring and skill enhancement."
        )

    elif avg_score >= 55:

        st.warning(
            "Average Students → Additional practice sessions recommended."
        )

    else:

        st.error(
            "At-Risk Students → Immediate academic intervention required."
        )

st.subheader("Download Results")

csv = df.to_csv(
    index=False
)

st.download_button(
    label="Download Clustered Students",
    data=csv,
    file_name="clustered_students.csv",
    mime="text/csv"
)