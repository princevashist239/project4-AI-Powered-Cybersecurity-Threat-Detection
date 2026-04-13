import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 1. Load Dataset
data = pd.read_csv("data/CICIDS2017.csv")

# 2. Preprocessing: Convert text 'protocol_type' to numbers
# TCP -> 0, UDP -> 1, ICMP -> 2 (based on your CSV)
data['protocol_type'] = data['protocol_type'].astype('category').cat.codes

# 3. Features (X) aur Target (y) separate karein
# Hum 5 columns use kar rahe hain: packet_size, failed_logins, request_frequency, session_duration, protocol_type
X = data.drop("Attack_Label", axis=1)
y = data["Attack_Label"]

# 4. Data Split (Training & Testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Model Training
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# 6. Accuracy Check
y_pred = model.predict(X_test)
print(f"Model Accuracy: {accuracy_score(y_test, y_pred)*100:.2f}%")

# 7. Save the Model
# Ye file 'models' folder mein save hogi
joblib.dump(model, "models/cybersecurity_model.pkl")
print("Model saved successfully as models/cybersecurity_model.pkl")