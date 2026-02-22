import pandas as pd


class MomentumAnalyzer:


    def compute_momentum(self, events, window_size=5):

        events['time_window'] = (
            events['minute'] // window_size
        ) * window_size


        momentum_counts = (
            events.groupby(['time_window','team'])
            .size()
            .reset_index(name='event_count')
        )


        momentum_table = momentum_counts.pivot(
            index='time_window',
            columns='team',
            values='event_count'
        ).fillna(0)


        teams = momentum_table.columns.tolist()

        if len(teams) == 2:

            momentum_table['momentum_diff'] = (
                momentum_table[teams[0]] -
                momentum_table[teams[1]]
            )


        return momentum_table
