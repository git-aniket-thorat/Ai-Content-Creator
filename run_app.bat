@echo off
REM Content Creation Agent - Streamlit App Launcher
REM This script starts the Streamlit web UI for the Content Creation Agent

cd /d "%~dp0"
echo Starting Content Creation Agent Streamlit App...
echo.
echo Opening app at: http://localhost:8501
echo.
python -m streamlit run streamlit_app.py --server.port 8501
pause
