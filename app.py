# import streamlit as st
# import sys
# import os
# import pandas as pd

# sys.path.append(os.path.abspath("."))

# from src.data_loader import DataLoader
# from src.player_intelligence import PlayerIntelligenceAnalyzer
# from src.possession import PossessionAnalyzer
# from src.momentum import MomentumAnalyzer
# from src.passing_network import PassingNetworkAnalyzer
# from src.team_clustering import TeamClusterModel


# st.set_page_config(layout="wide")

# st.title("AI Football Intelligence Engine")

# # -------------------------
# # LOAD DATA LOADER
# # -------------------------

# loader = DataLoader()

# player_analyzer = PlayerIntelligenceAnalyzer()
# possession_analyzer = PossessionAnalyzer()
# momentum_analyzer = MomentumAnalyzer()
# passing_analyzer = PassingNetworkAnalyzer()


# # -------------------------
# # SELECT COMPETITION
# # -------------------------

# competitions = loader.load_competitions()

# competition_names = competitions['competition_name'].unique()

# selected_comp = st.selectbox(
#     "Select Competition",
#     competition_names
# )

# competition_row = competitions[
#     competitions['competition_name'] == selected_comp
# ].iloc[0]

# competition_id = competition_row['competition_id']
# season_id = competition_row['season_id']


# # -------------------------
# # LOAD ALL MATCHES FOR TOURNAMENT
# # -------------------------

# matches = loader.load_matches(
#     competition_id,
#     season_id
# )

# matches['match_label'] = (
#     matches['home_team'] + " vs " + matches['away_team']
# )


# # -------------------------
# # SELECT INTELLIGENCE LEVEL
# # -------------------------

# view_type = st.radio(
#     "Select Intelligence Level",
#     [
#         "Tournament Intelligence",
#         "Team Intelligence",
#         "Match Intelligence"
#     ]
# )


# # =========================
# # TOURNAMENT INTELLIGENCE
# # =========================

# if view_type == "Tournament Intelligence":

#     st.header("Tournament Intelligence")

#     st.write("Loading all match events...")

#     match_ids = matches['match_id'].tolist()

#     all_events = loader.load_multiple_match_events(match_ids)

#     st.success("Tournament data loaded")

#     # Tournament Player Rankings

#     st.subheader("Top Players in Tournament")

#     tournament_player_metrics = player_analyzer.compute_player_influence(all_events)

#     st.dataframe(
#         tournament_player_metrics.head(20)
#     )


#     # Tournament Team Possession

#     st.subheader("Team Possession Profiles")

#     possession_metrics = possession_analyzer.compute_possession_metrics(all_events)

#     st.dataframe(possession_metrics)


#     # Team Passing Dominance

#     st.subheader("Team Passing Centrality")

#     teams = all_events['team'].dropna().unique()

#     team_centrality_scores = []

#     for team in teams:

#         result = passing_analyzer.analyze_team_passing(all_events, team)

#         avg_centrality = result["centrality"]["centrality_score"].mean()

#         team_centrality_scores.append({
#             "team": team,
#             "passing_control_score": avg_centrality
#         })

#     centrality_df = pd.DataFrame(team_centrality_scores)

#     centrality_df = centrality_df.sort_values(
#         "passing_control_score",
#         ascending=False
#     )

#     st.dataframe(centrality_df)


# # =========================
# # TEAM INTELLIGENCE
# # =========================

# elif view_type == "Team Intelligence":

#     st.header("Team Intelligence")

#     teams = pd.unique(
#         matches[['home_team', 'away_team']].values.ravel()
#     )

#     selected_team = st.selectbox(
#         "Select Team",
#         teams
#     )

#     team_matches = matches[
#         (matches['home_team'] == selected_team) |
#         (matches['away_team'] == selected_team)
#     ]

#     match_ids = team_matches['match_id'].tolist()

#     team_events = loader.load_multiple_match_events(match_ids)

#     team_events = team_events[
#         team_events['team'] == selected_team
#     ]

#     st.success("Team data loaded")

#     # Team Player Rankings

#     st.subheader("Best Players in Team")

#     player_metrics = player_analyzer.compute_player_influence(team_events)

#     st.dataframe(player_metrics)


#     # Team Possession

#     st.subheader("Team Possession Profile")

#     possession_metrics = possession_analyzer.compute_possession_metrics(team_events)

#     st.dataframe(possession_metrics)


#     # Team Passing Intelligence

#     st.subheader("Team Passing Intelligence")

#     passing_result = passing_analyzer.analyze_team_passing(
#         team_events,
#         selected_team
#     )

#     st.dataframe(
#         passing_result["centrality"]
#     )


# # =========================
# # MATCH INTELLIGENCE
# # =========================

# elif view_type == "Match Intelligence":

#     st.header("Match Intelligence")

#     selected_match = st.selectbox(
#         "Select Match",
#         matches['match_label']
#     )

#     match_row = matches[
#         matches['match_label'] == selected_match
#     ].iloc[0]

#     match_id = match_row['match_id']

#     events = loader.load_match_events(match_id)

#     teams = events['team'].dropna().unique()

#     selected_team = st.selectbox(
#         "Select Team",
#         teams
#     )


#     # Player Intelligence

#     st.subheader("Player Intelligence")

#     player_metrics = player_analyzer.compute_player_influence(events)

#     st.dataframe(
#         player_metrics[
#             player_metrics['team'] == selected_team
#         ]
#     )


#     # Possession Intelligence

#     st.subheader("Possession Intelligence")

#     possession_metrics = possession_analyzer.compute_possession_metrics(events)

#     st.dataframe(possession_metrics)


#     # Momentum Intelligence

#     st.subheader("Momentum Intelligence")

#     momentum_table = momentum_analyzer.compute_momentum(events)

#     st.line_chart(momentum_table)


#     # Passing Intelligence

#     st.subheader("Passing Intelligence")

#     passing_result = passing_analyzer.analyze_team_passing(
#         events,
#         selected_team
#     )

#     st.dataframe(
#         passing_result["centrality"]
#     )


import streamlit as st

from config.tournament_config import PRIMARY_TOURNAMENT

from src.cache import load_tournament_data

from src.player_intelligence import PlayerIntelligenceAnalyzer

from src.team_intellegence import TeamIntelligenceAnalyzer

from src.clustering import TeamClusterAnalyzer

from src.visualization import Visualizer


st.set_page_config(layout="wide")


st.title("AI Football Intelligence Engine")

st.header(PRIMARY_TOURNAMENT["name"])


competition_id = PRIMARY_TOURNAMENT["competition_id"]

season_id = PRIMARY_TOURNAMENT["season_id"]


matches, events = load_tournament_data(

    competition_id,

    season_id

)
st.write("Total matches:", matches.shape[0])
st.write("Unique teams:", events["team"].nunique())

view = st.sidebar.selectbox(

    "Select Analysis",

    [

        "Tournament Overview",

        "Team Analysis",

        "Player Analysis",

        "Match Analysis",

        "Playstyle Clustering"

    ]

)


player_analyzer = PlayerIntelligenceAnalyzer()

team_analyzer = TeamIntelligenceAnalyzer()

cluster_analyzer = TeamClusterAnalyzer()

visualizer = Visualizer()


if view == "Tournament Overview":

    st.subheader("Top Players")

    player_metrics = player_analyzer.compute_player_metrics(events)

    st.dataframe(player_metrics.head(20))


if view == "Team Analysis":

    teams = events["team"].dropna().unique()

    selected_team = st.selectbox("Select Team", teams)

    team_events = events[events["team"] == selected_team]

    team_metrics = team_analyzer.compute_team_metrics(team_events)

    st.dataframe(team_metrics)


if view == "Player Analysis":

    players = events["player"].dropna().unique()

    selected_player = st.selectbox("Select Player", players)

    player_events = events[events["player"] == selected_player]

    st.dataframe(player_events)


if view == "Match Analysis":

    matches["label"] = matches["home_team"] + " vs " + matches["away_team"]

    selected_match = st.selectbox(

        "Select Match",

        matches["label"]

    )

    st.write(selected_match)


if view == "Playstyle Clustering":

    team_metrics = team_analyzer.compute_team_metrics(events)

    clustered = cluster_analyzer.cluster_teams(team_metrics)

    fig = visualizer.plot_clusters(clustered)

    st.plotly_chart(fig)