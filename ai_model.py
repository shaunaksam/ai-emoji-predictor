import numpy as np
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# --- Load all the necessary assets ---
# Make sure these files are in the same directory as this script
model = load_model('emoji_prediction_model.keras')

with open('tokenizer.pickle', 'rb') as handle:
    tokenizer = pickle.load(handle)

with open('label_encoder.pickle', 'rb') as handle:
    label_encoder = pickle.load(handle)
# ------------------------------------

MAX_LENGTH = 10 

def predict_top_emojis_ai(text, top_k=5):
    """
    Predicts the top K emojis for a given text using the trained AI model.
    """
    # 1. Preprocess the input text just like for the training data
    text_sequence = tokenizer.texts_to_sequences([text])
    padded_text = pad_sequences(text_sequence, maxlen=MAX_LENGTH, padding='post', truncating='post')

    # 2. Get the model's prediction (a probability distribution over all emojis)
    prediction = model.predict(padded_text)

    # 3. Get the indices of the top K predictions
    top_indices = prediction[0].argsort()[-top_k:][::-1]

    # 4. Convert the indices back to their emoji labels
    top_emojis = label_encoder.inverse_transform(top_indices)
    
    # 5. Get the confidence scores for the top K emojis
    top_scores = prediction[0][top_indices]

    # 6. Format the output
    results = [(emoji, score) for emoji, score in zip(top_emojis, top_scores)]

    return results

