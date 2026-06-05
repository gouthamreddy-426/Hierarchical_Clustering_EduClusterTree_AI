import matplotlib.pyplot as plt

from scipy.cluster.hierarchy import (
    linkage,
    dendrogram
)


def create_dendrogram(data):

    linked = linkage(
        data,
        method="ward"
    )

    fig, ax = plt.subplots(
        figsize=(12, 6)
    )

    dendrogram(
        linked,
        ax=ax
    )

    ax.set_title(
        "Hierarchical Clustering Dendrogram"
    )

    ax.set_xlabel(
        "Students"
    )

    ax.set_ylabel(
        "Distance"
    )

    return fig