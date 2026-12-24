import json

db = {
    "analytics": {
        "emotion_history": [],
        "mood_trends": {},
        "satisfaction_trends": []
    },
    "user_profiles": {}
}

def log_emotion(emotion_label, valence, energy):
    db["analytics"]["emotion_history"].append({
        "label": emotion_label,
        "valence": valence,
        "energy": energy
    })
    
    if emotion_label in db["analytics"]["mood_trends"]:
        db["analytics"]["mood_trends"][emotion_label] += 1
    else:
        db["analytics"]["mood_trends"][emotion_label] = 1

def log_feedback(user_id, track_name, reward_score):
    db["analytics"]["satisfaction_trends"].append(reward_score)
    # mock logic for user
    if user_id not in db["user_profiles"]:
        db["user_profiles"][user_id] = {}
    
def get_analytics():
    return db["analytics"]
