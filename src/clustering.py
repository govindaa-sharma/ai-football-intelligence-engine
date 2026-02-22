import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA


class TeamClusterAnalyzer:


    def cluster_teams(self, team_metrics):

        features = team_metrics[

            ["passes", "shots", "total_events"]

        ]


        scaler = StandardScaler()

        scaled = scaler.fit_transform(features)


        n_teams = len(team_metrics)

        n_clusters = min(4, n_teams)

        if n_clusters < 2:
            return team_metrics  # not enough teams to cluster

        kmeans = KMeans(
            n_clusters=n_clusters,
            random_state=42
        )


        clusters = kmeans.fit_predict(scaled)


        team_metrics["cluster"] = clusters


        pca = PCA(n_components=2)

        pca_result = pca.fit_transform(scaled)


        team_metrics["pca1"] = pca_result[:, 0]

        team_metrics["pca2"] = pca_result[:, 1]


        return team_metrics