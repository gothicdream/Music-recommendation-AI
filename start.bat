@echo off
echo Starting Emotion Music AI...

echo Starting Backend Server...
start cmd /k "cd backend && python main.py"

echo Starting Frontend Server...
start cmd /k "cd frontend && streamlit run app.py"

echo Both servers are spinning up in new windows!
