from flask import Blueprint, jsonify, request
import json
from collections import Counter
from textblob import TextBlob


# Create a blueprint instead of a Flask app
capstone_bp = Blueprint("capstone", __name__)

#sensory word lists(example)
visual_words = {"see", "look", "dark", "light", "bright", "color", "image", "shine"}
auditory_words = {"hear", "sound", "noise", "peace", "quiet", "loud", "shout", "whisper", "buzz"}
tactile_words = {"feel", "touch", "soft", "hard", "rough", "smooth", "texture", "warm", "cold", "thick"}
olfactory_words = {"smell", "strong", "odor", "fragrance", "scent", "stink", "aroma"}
taste_words = {"sweet", "sour", "bitter", "spicy"}
emotion_words = {"happy", "sad", "angry", "disgusted", "surprised", "proud", "frustrated", "anxious", "embarassed", "ashamed"}

#Analysis and frequency count
def analyze_text(text):
    #splitting the words and counting the totalword length
    words_clean = [w.lower().strip("'.!?;:,") for w in text.split() if w.strip()]
    word_count = len(words_clean)

    # Word frequency
    freq = Counter(words_clean)
    top_words = freq.most_common(5)

    #sentiment analysis
    blob = TextBlob(text)
    sentiment = {
      "polarity": blob.sentiment.polarity,
      "subjectivity": blob.sentiment.subjectivity
    }

    #sensory word counts
    sensory_counts = {
        "visual": sum(freq.get(w,0) for w in visual_words),
        "auditory": sum(freq.get(w,0) for w in auditory_words),
        "tactile" : sum(freq.get(w,0) for w in tactile_words),
        "olfactory": sum(freq.get(w,0) for w in olfactory_words),
        "taste": sum(freq.get(w,0) for w in  taste_words),
        "emotion": sum(freq.get(w,0) for w in emotion_words)
    }

    return{
        "word_count" : word_count,
        "top_words" : top_words, #takes top 5
        "sentiment" : sentiment,
        "sensory_counts" : sensory_counts

    }

# flask route using JSON input

@capstone_bp.route("/analyze", methods=["POST"])
def analyze_json():
    data = request.get_json() #gets json data
    text = data.get("text", "") #gets the "text" field extracted
 
    if not text.strip():
        return jsonify({"error": "No text provided"}), 400
    
    result = analyze_text(text)
    return jsonify(result)

@capstone_bp.route("/analyze_file", methods=["POST"])
def analyze_file():
    
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400
    
    try:
        text = file.read().decode("utf-8")
    except Exception as e:
        return jsonify({"error": "Failed to read file"})
    
    if not text.strip():
        return jsonify({"error": "Uploaded file is empty"}), 400
    
    result = analyze_text(text)
    return jsonify({
        "filename": file.filename,
        "analysis": result
    })
    