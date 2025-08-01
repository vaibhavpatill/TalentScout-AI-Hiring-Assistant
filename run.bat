@echo off
echo Starting TalentScout AI Hiring Assistant...
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Running tests...
python test_app.py
if %errorlevel% neq 0 (
    echo Tests failed! Please check the code.
    pause
    exit /b 1
)
echo.
echo Starting Streamlit application...
streamlit run app.py
pause