from flask import Flask, request, render_template
from flask_cors import CORS
import sqlite3
from datetime import datetime
import os

# ---------------- PATHS ----------------
BASE = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE, 'heart.db')

# ---------------- APP ----------------
app = Flask(__name__)
CORS(app)

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS assessments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, email TEXT, age INTEGER, gender TEXT,
        systolic_bp INTEGER, diastolic_bp INTEGER, cholesterol INTEGER,
        bmi REAL, smoking INTEGER, diabetes INTEGER,
        risk TEXT, feedback TEXT, created_at TEXT)''')
    conn.commit()
    conn.close()

init_db()

# ---------------- FEEDBACK ----------------
FEEDBACK = {
    'high': 'HIGH RISK: Please consult a cardiac specialist immediately.',
    'medium': 'MEDIUM RISK: Improve lifestyle, exercise regularly.',
    'low': 'LOW RISK: Maintain healthy habits.'
}

# ---------------- PREDICTION LOGIC ----------------
def predict_risk(features):
    age, sys_bp, dia_bp, chol, bmi, smoking, diabetes = features

    score = 0
    score += 1 if age > 55 else 0
    score += 1 if sys_bp > 140 else 0
    score += 1 if chol > 240 else 0
    score += 1 if bmi > 30 else 0
    score += 1 if smoking else 0
    score += 1 if diabetes else 0

    if score >= 4:
        return 'high'
    elif score >= 2:
        return 'medium'
    else:
        return 'low'

# ---------------- ROUTES ----------------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/assess', methods=['POST'])
def assess():
    data = request.form.to_dict()

    name = data.get('name','')
    email = data.get('email','')
    age = int(data.get('age',0))
    gender = data.get('gender','Other')
    systolic_bp = int(data.get('systolic_bp',0))
    diastolic_bp = int(data.get('diastolic_bp',0))
    cholesterol = int(data.get('cholesterol',0))
    bmi = float(data.get('bmi',0))

    smoking = 1 if data.get('smoking') in ['1','on','true','yes'] else 0
    diabetes = 1 if data.get('diabetes') in ['1','on','true','yes'] else 0

    features = [age, systolic_bp, diastolic_bp, cholesterol, bmi, smoking, diabetes]

    risk = predict_risk(features)
    feedback = FEEDBACK[risk]

    # Save to DB
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''INSERT INTO assessments 
        (name,email,age,gender,systolic_bp,diastolic_bp,cholesterol,bmi,smoking,diabetes,risk,feedback,created_at)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)''',
        (name,email,age,gender,systolic_bp,diastolic_bp,cholesterol,bmi,smoking,diabetes,risk,feedback,datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()

    return render_template('index.html', result={'risk':risk,'feedback':feedback})

@app.route('/history')
def history():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT name,age,gender,systolic_bp,diastolic_bp,cholesterol,bmi,smoking,diabetes,risk,created_at FROM assessments ORDER BY created_at DESC')
    rows = cur.fetchall()
    conn.close()
    return render_template('history.html', rows=rows)

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)