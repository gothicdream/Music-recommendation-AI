import streamlit as st
import pandas as pd
import plotly.express as px
from utils import get_emotion, get_recommendation, get_lyrics, send_feedback, get_analytics

st.set_page_config(page_title="Emotion Music AI", layout="wide")

st.title("🎵 Emotion-Aware Music & Lyric Generator")

user_id = st.sidebar.text_input("User ID", value="user_123")

# Removed mode selection, showing everything on one page
st.header("Dashboard")
col1, col2 = st.columns([1, 1])

with col1:
    st.header("1. Tell us how you feel")
    user_text = st.text_area("Write a few sentences about your mood or day...", height=150)
    
    if st.button("Analyze & Recommend") and user_text:
        with st.spinner("Analyzing emotion..."):
            rec_data = get_recommendation(user_text, user_id)
            
        if rec_data:
            st.session_state["emotion"] = rec_data["emotion"]
            st.session_state["playlist"] = rec_data["playlist"]
            st.session_state["path"] = rec_data["emotional_path"]
            
with col2:
    if "emotion" in st.session_state:
        st.header("2. Emotional Profile")
        emo = st.session_state["emotion"]
        st.write(f"**Detected Emotion:** {emo['detected_emotion'].upper()}")
        st.write(f"**Valence:** {emo['valence']}")
        st.write(f"**Energy:** {emo['energy']}")
        
        st.subheader("Emotion Generation")
        if st.button("Generate AI Lyrics"):
            with st.spinner("Writing lyrics..."):
                lyrics_data = get_lyrics(emo["detected_emotion"])
                if lyrics_data:
                    st.text_area("Generated Lyrics", lyrics_data["lyrics"], height=200)

st.divider()

if "playlist" in st.session_state:
    st.header("3. Recommended Playlist")
    
    cols = st.columns(3)
    for idx, track in enumerate(st.session_state["playlist"]):
        with cols[idx % 3]:
            st.info(f"**{track['name']}**\n\nArtist: {track['artist']}\n\nConfidence: {track['confidence']}")
            
            feedback = st.radio(f"Rate '{track['name']}'", [1.0, 0.5, 0.0], horizontal=True, key=f"fb_{idx}")
            if st.button(f"Submit Feedback", key=f"btn_{idx}"):
                send_feedback(user_id, track["name"], feedback)
                st.success("Feedback sent! RL optimizing...")

st.divider()

st.header("Analytics")
stats = get_analytics()

if stats:
    st.subheader("Mood Trends")
    mood_trends = stats.get("mood_trends", {})
    if mood_trends:
        df_moods = pd.DataFrame(list(mood_trends.items()), columns=["Emotion", "Count"])
        fig = px.pie(df_moods, names="Emotion", values="Count", title="Emotion Distribution")
        st.plotly_chart(fig)
    else:
        st.write("No mood data yet.")
        
    st.subheader("Emotion History (Valence & Energy)")
    history = stats.get("emotion_history", [])
    if history:
        df_history = pd.DataFrame(history)
        fig2 = px.scatter(df_history, x="valence", y="energy", color="label", title="Valence vs Energy")
        st.plotly_chart(fig2)
    else:
        st.write("No history data yet.")
        
    st.subheader("Satisfaction Trends")
    satisfaction = stats.get("satisfaction_trends", [])
    if satisfaction:
        df_sat = pd.DataFrame({"Feedback Score": satisfaction})
        st.line_chart(df_sat)
    else:
        st.write("No feedback yet.")
else:
    st.error("Could not load analytics.")
