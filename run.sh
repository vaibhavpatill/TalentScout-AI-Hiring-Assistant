#!/bin/bash

echo "Starting TalentScout AI Hiring Assistant..."
echo

echo "Installing dependencies..."
pip install -r requirements.txt
echo

echo "Running tests..."
python test_app.py
if [ $? -ne 0 ]; then
    echo "Tests failed! Please check the code."
    exit 1
fi
echo

echo "Starting Streamlit application..."
streamlit run app.py