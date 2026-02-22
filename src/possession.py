import pandas as pd


class PossessionAnalyzer:


    def compute_possession_metrics(self, events):

        possession_counts = (
            events.groupby('team')['possession']
            .nunique()
        )

        total_possessions = possession_counts.sum()

        possession_percentage = (
            possession_counts / total_possessions
        ) * 100


        events['timestamp_seconds'] = (
            pd.to_timedelta(events['timestamp'])
            .dt.total_seconds()
        )


        possession_duration = (
            events.groupby(['team','possession'])
            ['timestamp_seconds']
            .agg(['min','max'])
        )

        possession_duration['duration'] = (
            possession_duration['max'] -
            possession_duration['min']
        )


        avg_duration = (
            possession_duration
            .groupby('team')['duration']
            .mean()
        )


        match_duration = events['minute'].max()

        events_per_team = (
            events.groupby('team').size()
        )

        tempo = events_per_team / match_duration


        result = pd.DataFrame({

            'possession_percentage': possession_percentage,

            'avg_possession_duration': avg_duration,

            'tempo': tempo

        })


        return result
