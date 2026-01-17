from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

# Load trained ML model
model = joblib.load("end_to_end_travel_cost_model_v2.pkl")

@app.route("/")
def home():
    return "Voyage Analytics API is running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    # Convert JSON values to list (same order as training)
    features = list(data.values())

    # Predict using model
    prediction = model.predict([features])[0]

    return jsonify({
        "total_trip_cost": round(float(prediction), 2)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

