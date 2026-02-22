import pandas as pd
import networkx as nx


class PassingNetworkAnalyzer:


    def extract_passes(self, events):

        passes = events[
            (events['type'] == 'Pass') &
            (events['pass_outcome'].isna())
        ].copy()


        passes = passes.dropna(
            subset=['location', 'pass_end_location', 'pass_recipient']
        )


        passes[['x_start','y_start']] = pd.DataFrame(
            passes['location'].tolist(),
            index=passes.index
        )


        passes[['x_end','y_end']] = pd.DataFrame(
            passes['pass_end_location'].tolist(),
            index=passes.index
        )


        return passes


    def compute_player_positions(self, passes):

        player_positions = (
            passes.groupby(['team','player'])
            [['x_start','y_start']]
            .mean()
            .reset_index()
        )


        return player_positions


    def compute_pass_connections(self, passes):

        pass_connections = (
            passes.groupby(['team','player','pass_recipient'])
            .size()
            .reset_index(name='pass_count')
        )


        return pass_connections


    def build_network_graph(self, pass_connections, team):

        team_connections = pass_connections[
            pass_connections['team'] == team
        ]


        G = nx.DiGraph()


        for _, row in team_connections.iterrows():

            passer = row['player']
            receiver = row['pass_recipient']
            weight = row['pass_count']

            G.add_edge(passer, receiver, weight=weight)


        return G


    def compute_centrality(self, G):

        degree_centrality = nx.degree_centrality(G)

        betweenness_centrality = nx.betweenness_centrality(
            G,
            weight='weight'
        )


        centrality_df = pd.DataFrame({

            'player': list(degree_centrality.keys()),

            'degree_centrality': list(degree_centrality.values()),

            'betweenness_centrality': list(
                betweenness_centrality.values()
            )

        })


        centrality_df['centrality_score'] = (

            centrality_df['degree_centrality'] * 0.5 +

            centrality_df['betweenness_centrality'] * 0.5

        )


        centrality_df = centrality_df.sort_values(
            'centrality_score',
            ascending=False
        )


        return centrality_df


    def analyze_team_passing(self, events, team):

        passes = self.extract_passes(events)

        player_positions = self.compute_player_positions(passes)

        pass_connections = self.compute_pass_connections(passes)

        G = self.build_network_graph(pass_connections, team)

        centrality = self.compute_centrality(G)


        return {

            "passes": passes,

            "player_positions": player_positions,

            "pass_connections": pass_connections,

            "network_graph": G,

            "centrality": centrality

        }
