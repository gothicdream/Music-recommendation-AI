import os
import requests
from core.db import log_feedback

# Use the key from environment or replace with actual key
LASTFM_API_KEY = os.getenv("LASTFM_API_KEY", "3477e59e9978a6b45694c29797cbee40")

def recommend_music(user_id: str, emotion_data: dict):
    emotion = emotion_data["detected_emotion"]
    
    # Map emotions to Last.fm tags
    mood_tags = {
        "joy": "happy",
        "sadness": "sad",
        "anger": "aggressive",
        "fear": "dark",
        "surprise": "electronic",
        "disgust": "grunge",
        "neutral": "chill"
    }
    tag = mood_tags.get(emotion, "pop")
    
    playlist = []
    
    # Fetch from Last.fm API
    try:
        url = f"http://ws.audioscrobbler.com/2.0/?method=tag.gettoptracks&tag={tag}&api_key={LASTFM_API_KEY}&format=json&limit=5"
        res = requests.get(url, timeout=5)
        if res.status_code == 200:
            data = res.json()
            tracks = data.get("tracks", {}).get("track", [])
            # Some results might differ slightly so let's handle list or dict
            if isinstance(tracks, dict):
                tracks = [tracks]
            for t in tracks:
                playlist.append({
                    "name": t.get("name", "Unknown Track"),
                    "artist": t.get("artist", {}).get("name", "Unknown Artist") if isinstance(t.get("artist"), dict) else t.get("artist", "Unknown Artist"),
                    "confidence": 0.95
                })
        else:
            print(f"Last.fm API returned status {res.status_code}: {res.text}")
    except Exception as e:
        print(f"Last.fm API fetch failed: {e}")
            
    # Mock emotional path progression (e.g. slowly moving towards neutral or happy)
    emotional_path = [
        {"step": 1, "target_emotion": emotion},
        {"step": 2, "target_emotion": "neutral"},
        {"step": 3, "target_emotion": "joy"}
    ]
    
    return {
        "playlist": playlist,
        "emotional_path": emotional_path
    }

def collect_feedback(user_id: str, track_name: str, reward_score: float):
    # Here we would update Q-table or neural network weights based on reward
    log_feedback(user_id, track_name, reward_score)
