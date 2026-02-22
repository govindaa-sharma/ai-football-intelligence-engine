# # import pandas as pd
# # from sklearn.preprocessing import MinMaxScaler


# # class PlayerIntelligenceAnalyzer:


# #     def compute_player_influence(self, events):

# #         # ----------------------------
# #         # PASS EVENTS
# #         # ----------------------------

# #         passes = events[
# #             (events['type'] == 'Pass') &
# #             (events['pass_outcome'].isna())
# #         ].copy()


# #         passes = passes.dropna(
# #             subset=['location', 'pass_end_location']
# #         )


# #         passes[['x_start','y_start']] = pd.DataFrame(
# #             passes['location'].tolist(),
# #             index=passes.index
# #         )


# #         passes[['x_end','y_end']] = pd.DataFrame(
# #             passes['pass_end_location'].tolist(),
# #             index=passes.index
# #         )


# #         # Progressive passes
# #         passes['progression'] = (
# #             passes['x_end'] - passes['x_start']
# #         )


# #         progressive_passes = passes[
# #             passes['progression'] > 10
# #         ]


# #         # Key passes
# #         key_passes = passes[
# #             passes['pass_shot_assist'] == True
# #         ]


# #         # ----------------------------
# #         # CARRY EVENTS
# #         # ----------------------------

# #         carries = events[
# #             events['type'] == 'Carry'
# #         ].copy()


# #         carries = carries.dropna(
# #             subset=['location', 'carry_end_location']
# #         )


# #         carries[['x_start','y_start']] = pd.DataFrame(
# #             carries['location'].tolist(),
# #             index=carries.index
# #         )


# #         carries[['x_end','y_end']] = pd.DataFrame(
# #             carries['carry_end_location'].tolist(),
# #             index=carries.index
# #         )


# #         carries['progression'] = (
# #             carries['x_end'] - carries['x_start']
# #         )


# #         progressive_carries = carries[
# #             carries['progression'] > 5
# #         ]


# #         # ----------------------------
# #         # SHOTS
# #         # ----------------------------

# #         shots = events[
# #             events['type'] == 'Shot'
# #         ]


# #         # ----------------------------
# #         # PRESSURES
# #         # ----------------------------

# #         pressures = events[
# #             events['type'] == 'Pressure'
# #         ]


# #         # ----------------------------
# #         # DEFENSIVE ACTIONS
# #         # ----------------------------

# #         defensive_events = events[
# #             events['type'].isin([
# #                 'Duel',
# #                 'Interception',
# #                 'Block',
# #                 'Clearance'
# #             ])
# #         ]


# #         # ----------------------------
# #         # BUILD PLAYER METRICS
# #         # ----------------------------

# #         player_total_events = (
# #             events.groupby(['team','player'])
# #             .size()
# #             .reset_index(name='total_events')
# #         )


# #         player_pass_count = (
# #             passes.groupby(['team','player'])
# #             .size()
# #             .reset_index(name='pass_count')
# #         )


# #         player_progressive_pass_count = (
# #             progressive_passes.groupby(['team','player'])
# #             .size()
# #             .reset_index(name='progressive_pass_count')
# #         )


# #         player_progressive_carries = (
# #             progressive_carries.groupby(['team','player'])
# #             .size()
# #             .reset_index(name='progressive_carries')
# #         )


# #         player_shot_count = (
# #             shots.groupby(['team','player'])
# #             .size()
# #             .reset_index(name='shot_count')
# #         )


# #         player_key_pass_count = (
# #             key_passes.groupby(['team','player'])
# #             .size()
# #             .reset_index(name='key_pass_count')
# #         )


# #         player_pressure_count = (
# #             pressures.groupby(['team','player'])
# #             .size()
# #             .reset_index(name='pressure_count')
# #         )


# #         player_defensive_actions = (
# #             defensive_events.groupby(['team','player'])
# #             .size()
# #             .reset_index(name='defensive_actions')
# #         )


# #         # ----------------------------
# #         # MERGE ALL METRICS
# #         # ----------------------------

# #         player_metrics = player_total_events


# #         merge_tables = [

# #             player_pass_count,
# #             player_progressive_pass_count,
# #             player_progressive_carries,
# #             player_shot_count,
# #             player_key_pass_count,
# #             player_pressure_count,
# #             player_defensive_actions

# #         ]


# #         for table in merge_tables:

# #             player_metrics = player_metrics.merge(
# #                 table,
# #                 on=['team','player'],
# #                 how='left'
# #             )


# #         player_metrics = player_metrics.fillna(0)


# #         # ----------------------------
# #         # NORMALIZE METRICS
# #         # ----------------------------

# #         scaler = MinMaxScaler()


# #         metrics_columns = [

# #             'total_events',
# #             'pass_count',
# #             'progressive_pass_count',
# #             'progressive_carries',
# #             'shot_count',
# #             'key_pass_count',
# #             'pressure_count',
# #             'defensive_actions'

# #         ]


# #         player_metrics[metrics_columns] = scaler.fit_transform(
# #             player_metrics[metrics_columns]
# #         )


# #         # ----------------------------
# #         # COMPUTE FINAL INFLUENCE SCORE
# #         # ----------------------------

# #         player_metrics['influence_score'] = (

# #             player_metrics['total_events'] * 0.20 +

# #             player_metrics['pass_count'] * 0.15 +

# #             player_metrics['progressive_pass_count'] * 0.15 +

# #             player_metrics['progressive_carries'] * 0.10 +

# #             player_metrics['shot_count'] * 0.15 +

# #             player_metrics['key_pass_count'] * 0.10 +

# #             player_metrics['defensive_actions'] * 0.10 +

# #             player_metrics['pressure_count'] * 0.05

# #         )


# #         # Sort descending
# #         player_metrics = player_metrics.sort_values(
# #             'influence_score',
# #             ascending=False
# #         )


# #         return player_metrics



import pandas as pd


class PlayerIntelligenceAnalyzer:


    def compute_player_metrics(self, events):

        passes = events[events["type"] == "Pass"]

        shots = events[events["type"] == "Shot"]

        pressures = events[events["type"] == "Pressure"]

        carries = events[events["type"] == "Carry"]


        player_metrics = events.groupby(

            ["player", "team"]

        ).size().reset_index(name="total_events")


        pass_count = passes.groupby(

            ["player", "team"]

        ).size().reset_index(name="passes")


        shot_count = shots.groupby(

            ["player", "team"]

        ).size().reset_index(name="shots")


        pressure_count = pressures.groupby(

            ["player", "team"]

        ).size().reset_index(name="pressures")


        carry_count = carries.groupby(

            ["player", "team"]

        ).size().reset_index(name="carries")


        player_metrics = player_metrics.merge(

            pass_count,

            on=["player", "team"],

            how="left"

        )


        player_metrics = player_metrics.merge(

            shot_count,

            on=["player", "team"],

            how="left"

        )


        player_metrics = player_metrics.merge(

            pressure_count,

            on=["player", "team"],

            how="left"

        )


        player_metrics = player_metrics.merge(

            carry_count,

            on=["player", "team"],

            how="left"

        )


        player_metrics = player_metrics.fillna(0)


        player_metrics["influence_score"] = (

            player_metrics["passes"] * 0.3 +

            player_metrics["shots"] * 0.3 +

            player_metrics["pressures"] * 0.2 +

            player_metrics["carries"] * 0.2

        )


        return player_metrics.sort_values(

            "influence_score",

            ascending=False

        )


