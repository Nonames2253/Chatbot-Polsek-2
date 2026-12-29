@echo off
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" -m streamlit run app.py
) else (
  py -3.12 -m streamlit run app.py
)
pause
