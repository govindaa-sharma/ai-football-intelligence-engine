import plotly.express as px


class Visualizer:


    def plot_clusters(self, team_metrics):

        fig = px.scatter(

            team_metrics,

            x="pca1",

            y="pca2",

            color="cluster",

            text="team",

            title="Team Playstyle Clusters"

        )


        return fig