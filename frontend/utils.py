import requests
import streamlit as st

API_URL = "http://localhost:8001"

def get_emotion(text):
    try:
        res = requests.post(f"{API_URL}/emotion", json={"user_text": text})
        return res.json()
    except Exception as e:
        st.error(f"Error connecting to backend: {e}")
        return None

def get_recommendation(text, user_id):
    try:
        res = requests.post(f"{API_URL}/recommend", json={"user_text": text, "user_id": user_id})
        res.raise_for_status()
        return res.json()
    except Exception as e:
        st.error(f"Error getting recommendation: {e}")
        return None

def get_lyrics(emotion):
    try:
        res = requests.post(f"{API_URL}/lyrics", json={"emotion": emotion})
        res.raise_for_status()
        return res.json()
    except Exception as e:
        st.error(f"Error getting lyrics: {e}")
        return None

def send_feedback(user_id, track_name, score):
    try:
        res = requests.post(f"{API_URL}/feedback", json={"user_id": user_id, "track_name": track_name, "reward_score": score})
        res.raise_for_status()
        return res.json()
    except Exception as e:
        st.error(f"Error sending feedback: {e}")
        return None

def get_analytics():
    try:
        res = requests.get(f"{API_URL}/analytics")
        res.raise_for_status()
        return res.json()
    except Exception as e:
        st.error(f"Error getting analytics: {e}")
        return None
