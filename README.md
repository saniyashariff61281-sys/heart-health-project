❤️ Heart Health Risk Assessment System

## Overview
This project predicts heart health risk based on user inputs like age, blood pressure, cholesterol, BMI, smoking, and diabetes.

It categorizes risk into:
- 🟢 Low
- 🔴 High


## Features
- User-friendly web interface (Flask)
- Risk prediction using rule-based logic
- Stores user history using SQLite database
- Displays previous assessments


## Technologies Used
- Python
- Flask
- HTML/CSS
- SQLite

## Project Structure 

HeartHealthProject/
│
├── backend/
│ ├── app.py
│ ├── heart.db
│
├── templates/
│ ├── index.html
│ ├── history.html
│
├── README.md

## How to Run

1. Clone repository:

git clone  https://github.com/saniyashariff61281-sys/heart-health-project.git

2. Navigate
cd heart-health-project/backend

3. Run
python app.py

4. Open browser:

http://127.0.0.1:5000/

## Risk Logic

Risk is calculated based on:
- Age > 55
- High BP
- High Cholesterol
- BMI > 30
- Smoking
- Diabetes


