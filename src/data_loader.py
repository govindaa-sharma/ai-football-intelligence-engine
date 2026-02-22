from statsbombpy import sb
import pandas as pd


class TournamentDataLoader:

    def __init__(self, competition_id, season_id):

        self.competition_id = competition_id
        self.season_id = season_id


    def load_matches(self):

        matches = sb.matches(

            competition_id=self.competition_id,

            season_id=self.season_id

        )

        return matches


    def load_match_events(self, match_id):

        return sb.events(match_id=match_id)


    def load_all_events(self):

        matches = self.load_matches()

        match_ids = matches["match_id"].tolist()

        all_events = []

        for match_id in match_ids:

            events = sb.events(match_id=match_id)

            all_events.append(events)

        return pd.concat(all_events, ignore_index=True)