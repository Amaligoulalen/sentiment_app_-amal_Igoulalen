@echo off
cd /d "%~dp0"
set PYTHONUTF8=1
".venv\Scripts\python.exe" -c "import urllib.request as u; assert b'tfidf-logreg' in u.urlopen('http://127.0.0.1:8016/health',timeout=2).read(); u.urlopen('http://127.0.0.1:8516/_stcore/health',timeout=2); u.urlopen('http://127.0.0.1:8116/',timeout=2)" 2>nul
if not errorlevel 1 (
    start "" "http://127.0.0.1:8516"
    exit /b 0
)
".venv\Scripts\python.exe" scripts\demo.py
if errorlevel 1 pause
