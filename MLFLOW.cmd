@echo off
cd /d "%~dp0mlops"
set PYTHONUTF8=1
set MLFLOW_TRACKING_URI=sqlite:///mlflow.db
".venv\Scripts\python.exe" -c "import urllib.request as u; u.urlopen('http://127.0.0.1:5016/health', timeout=2)" 2>nul
if not errorlevel 1 (
    start "" "http://127.0.0.1:5016"
    exit /b 0
)
echo Ouvrez http://127.0.0.1:5016 une fois le serveur pret.
".venv\Scripts\python.exe" -m mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5016
if errorlevel 1 pause
