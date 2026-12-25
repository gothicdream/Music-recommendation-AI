<div align="center">

<img width="100%" alt="Music Recommendation AI — Emotion-aware music discovery" src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,50:4338CA,100:06B6D4&height=230&section=header&text=Music%20Recommendation%20AI&fontSize=39&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38&desc=Emotion-Aware%20Music%20Discovery%20%7C%20Generative%20AI&descSize=16&descAlignY=59" />

# 🎧 Music Recommendation AI

**Feel the mood. Discover the music. Create the lyrics.**

An emotion-aware AI application that turns natural-language mood descriptions into music recommendations, emotional profiles, generated song lyrics, and interactive analytics.

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Transformers](https://img.shields.io/badge/Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/docs/transformers/)

[![Stars](https://img.shields.io/github/stars/gothicdream/Music-recommendation-AI?style=flat-square&color=yellow)](https://github.com/gothicdream/Music-recommendation-AI/stargazers)
[![Forks](https://img.shields.io/github/forks/gothicdream/Music-recommendation-AI?style=flat-square)](https://github.com/gothicdream/Music-recommendation-AI/forks)
[![Issues](https://img.shields.io/github/issues/gothicdream/Music-recommendation-AI?style=flat-square)](https://github.com/gothicdream/Music-recommendation-AI/issues)
[![Last commit](https://img.shields.io/github/last-commit/gothicdream/Music-recommendation-AI?style=flat-square)](https://github.com/gothicdream/Music-recommendation-AI/commits/main/)

[Overview](#-overview) • [Features](#-features) • [Architecture](#-system-architecture) • [Installation](#-getting-started) • [API](#-api-reference) • [Roadmap](#-roadmap)

</div>

---

## 🎯 Overview

Music is often a reflection of how we feel. Instead of requiring users to search for a genre or artist, this project allows them to describe their mood in everyday language.

The application classifies the emotion expressed in that text, maps the result to a music discovery tag, fetches matching tracks through Last.fm, and can generate lyrics conditioned on the detected emotion. It also collects track ratings and visualizes mood and feedback trends in a Streamlit dashboard.

This project demonstrates the integration of pretrained NLP models, generative AI, third-party APIs, REST services and interactive data visualization in a single Python application.

> **Project status:** Functional prototype. Music discovery is mood-based; persistent user personalization and reinforcement learning are planned extensions, not currently trained features.

## ✨ Features

| Feature | Description |
| :--- | :--- |
| 🧠 Emotion recognition | Classifies English text into seven emotion categories with a pretrained Transformer model. |
| 📊 Emotional profile | Displays the detected emotion and mapped valence and energy values. |
| 🎵 Music discovery | Requests up to five top tracks associated with the mood tag from Last.fm. |
| ✍️ AI lyric generation | Generates emotion-conditioned text using GPT-2, with template-based fallback output. |
| 🔄 Emotional progression | Returns an illustrative three-step emotional path from the detected emotion toward neutral and joy. |
| ⭐ Feedback collection | Accepts track ratings of 1.0, 0.5 or 0.0 through the dashboard. |
| 📈 Analytics dashboard | Displays emotion distribution, valence-versus-energy scatter plots and feedback score trends. |
| ⚡ REST API | Exposes five application endpoints with interactive OpenAPI documentation. |
| 🖥️ Windows launcher | Starts the backend and frontend through a batch file after setup. |

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User mood description] --> UI[Streamlit dashboard]
    UI <-->|HTTP / JSON| API[FastAPI REST API]
    API --> E[Emotion service]
    E --> M[DistilRoBERTa classifier]
    M --> E
    E -->|Emotion and mood tag| R[Music service]
    API --> R
    R <-->|Track metadata| L[Last.fm API]
    API --> G[Lyric service]
    G <-->|Text generation| GPT[GPT-2]
    E --> D[(In-memory analytics)]
    R -->|Track feedback| D
    D -->|Mood and rating trends| API
```

### How it works

1. The user enters a text description of their current mood.
2. FastAPI passes the text to a pretrained emotion classifier.
3. The most probable emotion is selected and mapped to predefined valence and energy scores.
4. The recommendation service maps the emotion to a Last.fm tag and requests matching tracks.
5. Streamlit displays the emotional profile and recommended tracks; the user can request generated lyrics.
6. Track ratings and emotion events are recorded for dashboard analytics.

## 🤖 AI Models & Recommendation Logic

| Task | Model / method | Implementation |
| :--- | :--- | :--- |
| Emotion classification | [`j-hartmann/emotion-english-distilroberta-base`](https://huggingface.co/j-hartmann/emotion-english-distilroberta-base) | Pretrained English text classification |
| Valence and energy | Fixed emotion lookup | Hand-defined numeric mapping, not separately predicted scores |
| Track recommendations | [Last.fm `tag.getTopTracks`](https://www.last.fm/api/show/tag.getTopTracks) | Emotion-to-tag mapping and API retrieval |
| Lyric generation | [`gpt2`](https://huggingface.co/openai-community/gpt2) | Prompt-conditioned text generation |
| Feedback | Reward logging | Collects ratings; no policy or weight updates yet |

### Emotion-to-music mapping

| Emotion | Last.fm tag | Valence | Energy |
| :--- | :--- | ---: | ---: |
| Joy | `happy` | 0.8 | 0.7 |
| Sadness | `sad` | -0.8 | -0.5 |
| Anger | `aggressive` | -0.7 | 0.8 |
| Fear | `dark` | -0.6 | 0.6 |
| Surprise | `electronic` | 0.5 | 0.8 |
| Disgust | `grunge` | -0.6 | -0.2 |
| Neutral | `chill` | 0.0 | 0.0 |

Unknown emotion labels use the `pop` tag. The current track confidence field is a fixed placeholder (`0.95`), not a calibrated prediction score. If the emotion model cannot load, the service returns a mock joy classification; lyric generation also has a template fallback if the model is unavailable or inference fails. These fallbacks are not genuine model predictions.

## 🛠️ Technology Stack

| Layer | Technologies |
| :--- | :--- |
| Language | Python |
| Backend | FastAPI, Uvicorn, Pydantic |
| Frontend | Streamlit |
| AI / NLP | Hugging Face Transformers, PyTorch, DistilRoBERTa, GPT-2 |
| External music data | Last.fm API, Requests |
| Analytics | Pandas, Plotly, Streamlit charts |
| Storage | Python in-memory dictionary |
| Other declared dependency | scikit-learn (not used by the reviewed service code) |

## 📁 Project Structure

```text
Music-recommendation-AI/
├── backend/
│   ├── api/
│   │   └── routes.py              # API endpoints and request schemas
│   ├── core/
│   │   └── db.py                  # In-memory analytics and feedback
│   ├── services/
│   │   ├── emotion_service.py     # Emotion inference and score mapping
│   │   ├── music_service.py       # Last.fm recommendations and feedback
│   │   └── lyric_service.py       # GPT-2 lyric generation
│   ├── main.py                    # FastAPI application entry point
│   └── requirements.txt           # Backend dependencies
├── frontend/
│   ├── app.py                     # Streamlit dashboard
│   ├── utils.py                   # HTTP client for backend endpoints
│   └── requirements.txt           # Frontend dependencies
├── .gitignore
├── start.bat                      # Windows launcher
└── README.md
```

The tree highlights the primary application files.

## 🚀 Getting Started

### Prerequisites

- Python 3.11 recommended as a practical starting environment (the repository does not pin dependency versions).
- Git and pip.
- Internet access for initial Hugging Face model downloads and Last.fm requests.
- A [Last.fm API key](https://www.last.fm/api/account/create).
- Sufficient disk space and RAM for the pretrained models. A GPU is not required by the current code.

### 1. Clone the repository

```bash
git clone https://github.com/gothicdream/Music-recommendation-AI.git
cd Music-recommendation-AI
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

Run these commands from the repository root:

```bash
python -m pip install --upgrade pip
python -m pip install -r backend/requirements.txt
python -m pip install -r frontend/requirements.txt
```

### 4. Configure Last.fm

Obtain your API key from [Last.fm](https://www.last.fm/api/account/create). Set it in the terminal that will launch the backend:

**Windows PowerShell**

```powershell
$env:LASTFM_API_KEY = "YOUR_LASTFM_API_KEY"
```

**Linux / macOS**

```bash
export LASTFM_API_KEY="YOUR_LASTFM_API_KEY"
```

Never commit API keys to Git. The existing backend reads `LASTFM_API_KEY` but also contains a hardcoded default; maintainers should remove that default and rotate the exposed key if it belongs to them. The current code does not automatically load `.env` files.

### 5. Start the backend

From the repository root, with the virtual environment activated:

```bash
cd backend
python main.py
```

Alternatively:

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8001
```

Backend API: <http://localhost:8001> (use the defined endpoints; no root route is defined).

Interactive Swagger documentation: <http://localhost:8001/docs>.

### 6. Start the frontend

Open a second terminal in the repository root and activate the same virtual environment.

```bash
cd frontend
python -m streamlit run app.py
```

Open <http://localhost:8501> (Streamlit's default port; check terminal output if it changes).

### Optional: Windows quick launch

After installing dependencies, activating the environment, and setting the Last.fm API key, run from the project root:

```powershell
.\start.bat
```

The launcher opens separate command windows for the API and the Streamlit app. Use it for local development; the backend's default launcher binds to all network interfaces.

## 🎮 Using the Application

1. Enter a user ID in the sidebar.
2. Describe how you feel. For example: `I had a great day and feel excited about tomorrow.`
3. Select **Analyze & Recommend**.
4. Review your emotional profile and the returned track titles and artists.
5. Select **Generate AI Lyrics** to request text based on the detected emotion.
6. Rate recommended tracks and review the analytics section.

Results vary with model output and Last.fm availability. The dashboard displays music metadata; it does not stream audio. The API returns an emotional progression, but the current frontend does not render it as a dedicated visualization.

## 🔌 API Reference

**Base URL:** `http://localhost:8001`

| Method | Endpoint | JSON request fields | Purpose |
| :--- | :--- | :--- | :--- |
| POST | `/emotion` | `user_text` | Classify emotion and return probabilities, valence and energy. |
| POST | `/recommend` | `user_text`, `user_id` | Return an emotion result, playlist and emotional path. |
| POST | `/lyrics` | `emotion` | Return generated lyrics. |
| POST | `/feedback` | `user_id`, `track_name`, `reward_score` | Record a track rating. |
| GET | `/analytics` | None | Retrieve emotion history, mood counts and feedback scores. |

### Example: Get recommendations

```bash
curl -X POST http://localhost:8001/recommend \
  -H 'Content-Type: application/json' \
  -d '{"user_id":"demo_user","user_text":"I feel happy and energetic today"}'
```

**Windows PowerShell equivalent:**

```powershell
$body = @{ user_id = "demo_user"; user_text = "I feel happy and energetic today" } | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:8001/recommend" -Method Post -ContentType "application/json" -Body $body
```

The response contains `emotion`, `playlist`, and `emotional_path`. The playlist can be empty if Last.fm is unavailable or rejects the request.

### Example: Generate lyrics

```json
{
  "emotion": "joy"
}
```

Send to `POST /lyrics`. The response contains a `lyrics` string.

### Example: Submit feedback

```json
{
  "user_id": "demo_user",
  "track_name": "Example Track",
  "reward_score": 1.0
}
```

Send to `POST /feedback`. The dashboard uses `1.0`, `0.5`, and `0.0` as rating options.

See [Swagger UI](http://localhost:8001/docs) while the backend is running for the interactive schemas.

## 📊 Analytics Dashboard

| Visualization | What it shows |
| :--- | :--- |
| Emotion distribution | Count of recorded classifications for each emotion |
| Valence vs. energy | Scatter plot of predefined numeric emotion coordinates |
| Satisfaction trends | Submitted rating scores in recorded order |

The analytics are global and stored in process memory. They are not isolated by user ID, and restarting the backend clears the recorded history. Use the prototype with non-sensitive test text.

<!-- Maintainer: add a real dashboard screenshot once captured. Example:
![Application dashboard](assets/dashboard.png)
-->

## 🧩 Troubleshooting

| Problem | What to check |
| :--- | :--- |
| Frontend cannot connect | Verify the API is running on port `8001`, matching `frontend/utils.py`. |
| First launch is slow | Hugging Face model weights may be downloading and loading. |
| Empty recommendation list | Check internet access, API key validity and Last.fm service responses. |
| Only mock emotion or lyric output | Verify model download, dependency compatibility and available memory. |
| Analytics disappeared | This is expected after a backend restart; storage is not persistent. |

## ⚠️ Current Limitations

- The classifier estimates emotions expressed in English text; it does not measure a person's actual mental state.
- Track retrieval is mood-tag based, not a trained personalized ranking model.
- Returned track confidence is a constant placeholder, and emotional progression is illustrative.
- Feedback is recorded, but no reinforcement learning updates are performed.
- There is no durable database, authentication, or per-user analytics isolation.
- Generated lyrics are unreviewed model outputs and may not be suitable for all audiences or uses.
- Model fallbacks can return mock outputs; the prototype should not be used for clinical or mental-health decisions.

## 🗺️ Roadmap

- [x] FastAPI backend and Streamlit interface
- [x] Transformer-based emotion recognition
- [x] Last.fm mood-based music discovery
- [x] GPT-2 lyric generation
- [x] Track feedback collection and analytics
- [ ] Move API credentials entirely into environment configuration and use HTTPS for Last.fm requests
- [ ] Pin tested dependency versions and add automated tests
- [ ] Add persistent storage with SQLite or PostgreSQL
- [ ] Add authentication and user-specific analytics
- [ ] Implement feedback-driven ranking or a contextual bandit
- [ ] Replace placeholder confidence with meaningful ranking scores
- [ ] Visualize emotional progression in the frontend
- [ ] Add track links, dashboard screenshots and demo video
- [ ] Add Docker deployment and CI checks

## 🤝 Contributing

Ideas, bug reports, documentation updates and improvements are welcome. Open an [issue](https://github.com/gothicdream/Music-recommendation-AI/issues) or fork the repository and submit a pull request describing your changes and how you tested them.

## 📜 License

No explicit license was visible in the reviewed repository root. A public repository is not automatically open-source licensed. Check with the repository owner before redistributing or reusing the code beyond applicable GitHub permissions. Model and API usage are subject to their respective terms.

## 👨‍💻 Developer

<div align="center">

**Developed by GothicDream**

[![GitHub](https://img.shields.io/badge/GitHub-gothicdream-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/gothicdream)

If you find this project interesting, consider giving it a ⭐ on [GitHub](https://github.com/gothicdream/Music-recommendation-AI).

**Exploring the intersection of artificial intelligence, human emotion, and music.**

<img width="100%" alt="Music Recommendation AI footer" src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,50:4338CA,100:06B6D4&height=120&section=footer" />

</div>
