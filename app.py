import streamlit as st
from src.recommender import load_songs, recommend_songs

songs = load_songs("data/songs.csv")

st.title("🎵 Music Recommender System")

genre = st.selectbox("Genre", ["pop", "lofi", "rock", "jazz", "synthwave"])
mood = st.selectbox("Mood", ["happy", "chill", "intense", "relaxed", "moody", "focused"])
energy = st.slider("Energy", 0.0, 1.0, 0.5)

if st.button("Get Recommendations"):
    user_prefs = {
        "genre": genre,
        "mood": mood,
        "energy": energy
    }

    results = recommend_songs(user_prefs, songs)

    for song, score, explanation in results:
        st.write(f"### {song['title']} — {song['artist']}")
        st.write(f"Score: {score}")
        st.write(explanation)
        st.write("---")