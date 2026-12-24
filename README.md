# Emotion-Aware Music Recommendation & Generative Lyric AI Platform

This is a production-grade system that performs:
1. Emotion detection from text (using Hugging Face Transformers)
2. Music recommendation (mocked Last.fm API with Reinforcement Learning capabilities)
3. Generative AI Lyrics (using GPT-2 or fallback)
4. Emotion and Satisfaction Analytics

## Structure
- `backend/`: FastAPI application handling all API endpoints and AI inference
- `frontend/`: Streamlit interactive dashboard

## Requirements
Ensure you have Python 3.8+ installed.

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
API Documentation: Once running, visit `http://localhost:8000/docs`.

### Frontend Setup
```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

## API Endpoints List
- `POST /emotion`: Detect emotion from text input.
- `POST /recommend`: Generate music recommendations and emotional paths.
- `POST /lyrics`: Generate emotionally aligned lyrics.
- `POST /feedback`: Submit user feedback for reinforcement learning optimization.
- `GET /analytics`: Retrieve emotion history, trends, and satisfaction charts.
