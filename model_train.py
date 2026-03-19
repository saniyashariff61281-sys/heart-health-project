import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

BASE = os.path.dirname(__file__)
DATA_PATH = os.path.join(BASE, '..', 'data', 'heart.csv')
MODEL_PATH = os.path.join(BASE, '..', 'models', 'heart_model.joblib')

# Load dataset
df = pd.read_csv(DATA_PATH)

print("Columns:", df.columns)

# ---------------- CONVERT DATA ----------------

# Rename columns to match your app
df = df.rename(columns={
    'trestbps': 'systolic_bp',
    'chol': 'cholesterol',
    'fbs': 'diabetes'
})

# Create missing columns
df['diastolic_bp'] = df['systolic_bp'] - 40   # approx
df['bmi'] = 25  # default (since not available)
df['smoking'] = df['exang']  # use exercise angina as proxy

# Convert target → risk
def convert_risk(x):
    if x == 0:
        return 'low'
    else:
        return 'high'

df['risk'] = df['target'].apply(convert_risk)

# ---------------- FEATURES ----------------
features = ['age','systolic_bp','diastolic_bp','cholesterol','bmi','smoking','diabetes']

X = df[features]
y = df['risk']

# ---------------- TRAIN ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

print("Train Accuracy:", clf.score(X_train, y_train))
print("Test Accuracy:", clf.score(X_test, y_test))

# ---------------- SAVE ----------------
os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
joblib.dump(clf, MODEL_PATH)

print("✅ Model saved!")