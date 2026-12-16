@echo off
cd /d "%~dp0"
set PYTHONUTF8=1
set OMP_NUM_THREADS=2
".venv-tp7\Scripts\python.exe" scripts\demo_tp7.py
if errorlevel 1 pause
