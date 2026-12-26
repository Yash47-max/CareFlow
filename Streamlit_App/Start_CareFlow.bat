@echo off
cd /d "%~dp0"
echo Starting CareFlow...
python -m streamlit run app.py --server.address localhost
pause
