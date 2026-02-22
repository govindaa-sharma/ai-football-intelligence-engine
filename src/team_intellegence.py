import pandas as pd


class TeamIntelligenceAnalyzer:


    def compute_team_metrics(self, events):

        team_metrics = events.groupby("team").size(

        ).reset_index(name="total_events")


        passes = events[events["type"] == "Pass"]

        shots = events[events["type"] == "Shot"]


        pass_count = passes.groupby("team").size(

        ).reset_index(name="passes")


        shot_count = shots.groupby("team").size(

        ).reset_index(name="shots")


        team_metrics = team_metrics.merge(

            pass_count,

            on="team",

            how="left"

        )


        team_metrics = team_metrics.merge(

            shot_count,

            on="team",

            how="left"

        )


        return team_metrics.fillna(0)