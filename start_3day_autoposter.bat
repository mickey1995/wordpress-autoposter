@echo off
title 3-Day Auto-Posting Scheduler - aiflow.to
echo.
echo ===================================
echo  3-Day Auto-Posting Scheduler
echo  for aiflow.to
echo ===================================
echo.
echo Starting automatic posting...
echo Posts will be created every 3 days
echo.
echo Press Ctrl+C to stop the scheduler
echo.

:loop
python scheduler_3day.py
timeout /t 86400 >nul
goto loop