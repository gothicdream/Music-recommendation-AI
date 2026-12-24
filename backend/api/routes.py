from fastapi import APIRouter
from pydantic import BaseModel
from services.emotion_service import detect_emotion
from services.music_service import recommend_music, collect_feedback
from services.lyric_service import generate_lyrics
from core.db import get_analytics

router = APIRouter()

class EmotionRequest(BaseModel):
    user_text: str

class RecommendRequest(BaseModel):
    user_text: str
    user_id: str

class LyricRequest(BaseModel):
    emotion: str

class FeedbackRequest(BaseModel):
    user_id: str
    track_name: str
    reward_score: float

@router.post("/emotion")
async def analyze_emotion(req: EmotionRequest):
    result = detect_emotion(req.user_text)
    return result

@router.post("/recommend")
async def get_recommendation(req: RecommendRequest):
    emotion_result = detect_emotion(req.user_text)
    playlist_result = recommend_music(req.user_id, emotion_result)
    return {
        "emotion": emotion_result,
        "playlist": playlist_result["playlist"],
        "emotional_path": playlist_result["emotional_path"]
    }

@router.post("/lyrics")
async def create_lyrics(req: LyricRequest):
    lyrics = generate_lyrics(req.emotion)
    return {"lyrics": lyrics}

@router.post("/feedback")
async def provide_feedback(req: FeedbackRequest):
    collect_feedback(req.user_id, req.track_name, req.reward_score)
    return {"status": "success", "message": "Feedback recorded."}

@router.get("/analytics")
async def view_analytics():
    stats = get_analytics()
    return stats
