@echo off
cd /d "%~dp0mlops"
set PYTHONUTF8=1
set MLFLOW_TRACKING_URI=sqlite:///mlflow.db
".venv\Scripts\python.exe" -m mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5016
if errorlevel 1 pause
