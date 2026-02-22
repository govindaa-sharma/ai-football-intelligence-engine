import joblib


class TeamClusterModel:

    def __init__(self, scaler_path, model_path, cluster_labels):

        # Load scaler
        self.scaler = joblib.load(scaler_path)

        # Load clustering model
        self.model = joblib.load(model_path)

        # Store cluster labels
        self.cluster_labels = cluster_labels

        # Feature columns used for prediction
        self.features = [
            'passes_per_90',
            'progressive_passes_per_90',
            'carries_per_90',
            'shots_per_90',
            'pressures_per_90',
            'events_per_90'
        ]


    def predict_cluster(self, team_feature_df):

        # Scale features
        scaled = self.scaler.transform(
            team_feature_df[self.features]
        )

        # Predict cluster
        cluster = self.model.predict(scaled)[0]

        # Get tactical style label
        style = self.cluster_labels[cluster]

        return cluster, style
