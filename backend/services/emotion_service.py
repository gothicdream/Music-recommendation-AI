from transformers import pipeline

# We use a lightweight model for emotion classification
# For example, "j-hartmann/emotion-english-distilroberta-base"
classifier = None
try:
    classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", return_all_scores=True)
except Exception:
    classifier = None
    
# Mapping discrete emotions to valence and energy roughly
emotion_to_ve = {
    "joy": {"valence": 0.8, "energy": 0.7},
    "sadness": {"valence": -0.8, "energy": -0.5},
    "anger": {"valence": -0.7, "energy": 0.8},
    "fear": {"valence": -0.6, "energy": 0.6},
    "surprise": {"valence": 0.5, "energy": 0.8},
    "disgust": {"valence": -0.6, "energy": -0.2},
    "neutral": {"valence": 0.0, "energy": 0.0}
}
from core.db import log_emotion

def detect_emotion(text: str):
    global classifier
    if not classifier:
        try:
            classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", return_all_scores=True)
        except Exception:
            pass

    if not classifier:
        # Mock fallback if unable to download
        emotion_label = "joy"
        probabilities = [{"label": "joy", "score": 0.9}]
    else:
        res = classifier(text)[0]
        if isinstance(res, list):
            # It's a list of dicts (from return_all_scores=True)
            top_pred = max(res, key=lambda x: x["score"])
            emotion_label = top_pred["label"]
            probabilities = res
        else:
            # It's a single dict
            emotion_label = res["label"]
            probabilities = [res]
    
    ve = emotion_to_ve.get(emotion_label, {"valence": 0.0, "energy": 0.0})
    
    # Log analytics
    log_emotion(emotion_label, ve["valence"], ve["energy"])
    
    return {
        "detected_emotion": emotion_label,
        "probabilities": probabilities,
        "valence": ve["valence"],
        "energy": ve["energy"]
    }
