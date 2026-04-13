from flask import Flask, request, jsonify
import joblib
import numpy as np

# 1. Initialize the Flask application
app = Flask(__name__)

# 2. Load the trained model you created with train.py
# Make sure this file exists in your models/ folder!
model = joblib.load("models/cybersecurity_model.pkl")

@app.route('/predict', methods=['POST'])
def predict():
    # Get the JSON data from the request [cite: 360]
    data = request.get_json()
    
    # Extract features in the exact same order as your training data
    # Note: If you added 'protocol_type' to training, add it here too!
    features = np.array([[
        data["packet_size"], 
        data["failed_logins"], 
        data["request_frequency"],
        data["session_duration"],
        data["protocol_type"]
    ]])
    
    # Make a prediction using the loaded model [cite: 362]
    prediction = model.predict(features)
    
    # Return the result as JSON [cite: 363]
    return jsonify({
        "Threat_Detected": bool(prediction[0]),
        "Status": "ALARM" if prediction[0] else "SAFE"
    })

if __name__ == '__main__':
    # Start the Flask server on port 5000 [cite: 365, 371]
    app.run(debug=True)