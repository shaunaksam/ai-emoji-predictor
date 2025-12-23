import re

def predict_top_emojis(text, top_k=5):
    """
    Improved rule-based emoji predictor — uses whole-word keyword matching.
    """
    text = text.lower()
    
    emoji_keywords = {
        "😀": ["happy", "smile", "joy", "good", "great", "fun", "glad"],
        "😢": ["sad", "unhappy", "cry", "tears", "depress", "lonely", "hurt"],
        "😡": ["angry", "mad", "furious", "hate", "annoyed", "rage", "irritated"],
        "😍": ["love", "like", "heart", "adore", "crush", "beautiful", "cute"],
        "😱": ["shocked", "scared", "surprised", "wow", "oh no", "omg"],
        "😂": ["lol", "funny", "hilarious", "lmao", "rofl"],
        "😴": ["sleepy", "tired", "sleep", "yawn", "zzz"],
        "🤢": ["sick", "vomit", "gross", "ill", "disgusting"],
        "🤒": ["fever", "cold", "flu", "unwell"],
        "🤧": ["sneeze", "cough", "allergy"],
        "🥳": ["party", "celebrate", "birthday", "yay", "congrats"],
        "🤔": ["think", "hmm", "wonder", "consider", "curious"],
        "😎": ["cool", "awesome", "great", "swag", "chill"],
        "😭": ["crying", "pain", "heartbroken", "broken", "loss"],
        "🤗": ["hug", "comfort", "support", "together"],
        "😇": ["blessed", "thankful", "grateful", "peace"],
        "😋": ["food", "hungry", "yummy", "delicious", "eat", "snack"],
        "😐": ["meh", "neutral", "ok", "fine"],
        "😬": ["awkward", "cringe", "oops"],
        "🤯": ["mindblown", "crazy", "unbelievable", "insane"],
        "😤": ["frustrated", "ugh", "tired of", "annoyed"],
        "🤓": ["study", "nerd", "exam", "learn", "school", "college"],
        "😅": ["nervous", "relieved", "oops", "embarrassed"],
        "🥰": ["love", "warm", "sweet", "cute"],
        "🤡": ["clown", "stupid", "fool", "idiot"],
        "👀": ["look", "watch", "see", "observe"],
        "💪": ["strong", "gym", "workout", "power"],
        "💤": ["bored", "sleepy", "zzz"],
        "🔥": ["fire", "hot", "lit", "amazing"],
        "💀": ["dead", "kill", "rip", "skull", "dying"],
        "🌧️": ["rain", "storm", "cloudy", "wet"],
        "☀️": ["sunny", "bright", "summer", "shine"],
    }

    # Initialize scores
    scores = {e: 0 for e in emoji_keywords}

    # Match whole words
    for emoji, keywords in emoji_keywords.items():
        for kw in keywords:
            if re.search(rf"\b{re.escape(kw)}\b", text):
                scores[emoji] += 1

    # Sort and get top matches
    sorted_emojis = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_emojis = [(e, s) for e, s in sorted_emojis if s > 0][:top_k]

    if not top_emojis:
        top_emojis = [("🤖", 0)]

    return top_emojis
