import streamlit as st
from src.data_loader import TournamentDataLoader


@st.cache_data(show_spinner=True)

def load_tournament_data(competition_id, season_id):

    loader = TournamentDataLoader(

        competition_id,

        season_id

    )

    matches = loader.load_matches()

    events = loader.load_all_events()

    return matches, events