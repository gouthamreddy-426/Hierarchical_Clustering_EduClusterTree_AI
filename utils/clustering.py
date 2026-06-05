from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering


def perform_hierarchical_clustering(
        df,
        n_clusters=4
):

    features = [
        "Attendance",
        "Assignment_Score",
        "Quiz_Score",
        "Midterm_Score",
        "Final_Score"
    ]

    scaler = StandardScaler()

    scaled_data = scaler.fit_transform(
        df[features]
    )

    model = AgglomerativeClustering(
        n_clusters=n_clusters
    )

    clusters = model.fit_predict(
        scaled_data
    )

    df["Cluster"] = clusters

    return df, scaled_data