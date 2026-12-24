@echo off
rem Eigenes Fenster, damit Strg+C ohne Rueckfrage beendet
cd /d "%~dp0"
set "PY=python"
if exist "..\venv\Scripts\python.exe" set "PY=..\venv\Scripts\python.exe"
start "DigiHub Tracker Webseite" "%PY%" webseite_starten.py
if errorlevel 1 pause
