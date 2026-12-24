from flask import Flask, render_template, request, jsonify
import numpy as np
from urllib.parse import urlparse
from utils.feature_extraction import extract_features

app = Flask(__name__)

MODEL_PATH = "model/phishing_model_numpy.npz"
model = np.load(MODEL_PATH, allow_pickle=True)

weights = model["weights"]
mean = model["mean"]
scale = model["scale"]
feature_names = model["feature_names"]


def predict_url(url):
    features = extract_features(url)

    values = np.array(
        [features[name] for name in feature_names],
        dtype=np.float64
    )

    values = (values - mean) / scale
    values = np.insert(values, 0, 1.0)

    score = np.clip(values @ weights, -30, 30)
    legitimate_probability = 1 / (1 + np.exp(-score))
    phishing_probability = 1 - legitimate_probability

    if features.get("brand_typo_detected", 0) == 1:
        result = "Suspicious"
        reason = "Possible brand impersonation or typo domain"
    elif phishing_probability >= 0.5:
        result = "Phishing"
        reason = "ML model detected phishing indicators"
    else:
        result = "Legitimate"
        reason = "No phishing indicators detected by this model"

    return {
        "result": result,
        "reason": reason,
        "brand_typo_score": features.get("brand_typo_score", 0),
        "phishing_probability": round(float(phishing_probability) * 100, 2),
        "legitimate_probability": round(float(legitimate_probability) * 100, 2)
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    url = str(data.get("url", "")).strip()

    if not url:
        return jsonify({"error": "Please enter a URL"}), 400

    parsed = urlparse(url if "://" in url else "http://" + url)

    if not parsed.hostname or "." not in parsed.hostname:
        return jsonify({"error": "Please enter a valid website URL"}), 400

    try:
        return jsonify(predict_url(url))
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify({"error": "Prediction failed"}), 500


if __name__ == "__main__":
    app.run(debug=True)
