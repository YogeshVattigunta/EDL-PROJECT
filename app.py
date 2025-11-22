from flask import Flask, render_template, request, jsonify
import base64
import cv2
import numpy as np
import requests
import json

app = Flask(__name__)

GEMINI_MODEL = "gemini-2.5-flash-preview-09-2025"
API_KEY = "AIzaSyBW-WFNfGORwtPIUWMlPyRESqg81dfwS2A"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent?key={API_KEY}"

def base64_to_cv(img_base64):
    img_bytes = base64.b64decode(img_base64)
    img_array = np.frombuffer(img_bytes, np.uint8)
    return cv2.imdecode(img_array, cv2.IMREAD_COLOR)

def encode_cv2(img):
    _, buf = cv2.imencode(".jpg", img)
    return base64.b64encode(buf).decode("utf-8")

def call_gemini(encoded_img):
    headers = {"Content-Type": "application/json"}

    payload = {
        "contents": [{
            "parts": [
                {"text": "Identify the primary emotion in this face."},
                {
                    "inlineData": {
                        "mimeType": "image/jpeg",
                        "data": encoded_img
                    }
                }
            ]
        }],
        "systemInstruction": {
            "parts": [{"text": "Respond with ONLY one emotion word."}]
        }
    }

    r = requests.post(API_URL, headers=headers, data=json.dumps(payload))
    try:
        return r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
    except:
        return "Error"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/detect")
def detect():
    return render_template("detect.html")

@app.route("/detect_emotion", methods=["POST"])
def detect_emotion():
    img_b64 = request.json["image"]
    img = base64_to_cv(img_b64)
    encoded = encode_cv2(img)
    emotion = call_gemini(encoded)
    return jsonify({"emotion": emotion})

if __name__ == "__main__":
    app.run(debug=True)
