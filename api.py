from flask import Flask, request, jsonify
from extractor import extract_skills

app = Flask(__name__)

@app.route("/")
def home():
    return "API is working!"

@app.route("/extract", methods=["POST"])
def extract():
    data = request.json
    transcript = data["transcript"]
    skills = extract_skills(transcript)
    return jsonify({"skills": skills})

if __name__ == "__main__":
    app.run(debug=True)