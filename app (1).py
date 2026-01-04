import streamlit as st
import pandas as pd
import plotly.express as px
import time

st.set_page_config(page_title="Spotify GenZ Dashboard", layout="wide")

with st.empty():
    st.markdown("<h1 style='text-align:center;color:#1DB954;'>🎧 Spotify Gen-Z Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>Loading your vibes...</p>", unsafe_allow_html=True)
    time.sleep(2)

df = pd.read_csv("spotify.csv")

st.sidebar.header("🎛️ Filters")
genre = st.sidebar.multiselect("Genre", df.Genre.unique(), df.Genre.unique())
artist = st.sidebar.multiselect("Artist", df.Artist.unique(), df.Artist.unique())
region = st.sidebar.multiselect("Region", df.Region.unique(), df.Region.unique())

filtered = df[df.Genre.isin(genre) & df.Artist.isin(artist) & df.Region.isin(region)]

c1,c2,c3 = st.columns(3)
c1.metric("Total Plays", f"{filtered.Plays.sum():,}")
c2.metric("Total Likes", f"{filtered.Likes.sum():,}")
c3.metric("Playlist Adds", f"{filtered.Added_to_Playlists.sum():,}")

fig1 = px.bar(filtered, x="Song", y="Plays", color="Genre", title="Most Played Songs")
st.plotly_chart(fig1, use_container_width=True)

fig2 = px.pie(filtered, values="Plays", names="Genre", title="Genre Popularity")
st.plotly_chart(fig2, use_container_width=True)

fig3 = px.scatter(filtered, x="Likes", y="Plays", size="Added_to_Playlists",
                  color="Artist", title="Likes vs Plays")
st.plotly_chart(fig3, use_container_width=True)

st.success("✨ Spotify vibes only ✨")
