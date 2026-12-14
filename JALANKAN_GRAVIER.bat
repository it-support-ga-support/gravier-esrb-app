@echo off
cd /d "%~dp0"
echo ==========================================================
echo   Menjalankan GRAVIER - Game Rating ^& Age Verifier
echo ==========================================================
if exist ".venv\Scripts\streamlit.exe" (
    ".venv\Scripts\streamlit.exe" run app.py
) else (
    streamlit run app.py
)
pause
