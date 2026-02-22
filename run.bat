@echo off
echo Activating Environment...
call venv\Scripts\activate
echo Running Collector...
python collector.py
echo.
echo -----------------------------------
echo Script finished.
pause