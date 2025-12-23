import numpy as np
from tensorflow.keras.preprocessing.sequence import pad_sequences

def predict_emoji(text, model, tokenizer, label_encoder, max_len=30):
    """
    Predict the most likely emoji for a single text input.
    
    Args:
        text (str): Input text
        model: Trained Keras model
        tokenizer: Trained tokenizer
        label_encoder: Trained sklearn LabelEncoder
        max_len (int): Max sequence length used in training
    
    Returns:
        str: Predicted emoji
    """
    # Convert text to sequence
    seq = tokenizer.texts_to_sequences([text])
    seq = pad_sequences(seq, maxlen=max_len, padding='post')

    # Predict
    preds = model.predict(seq, verbose=0)
    pred_index = np.argmax(preds)
    
    # Map back to emoji
    pred_emoji = label_encoder.inverse_transform([pred_index])[0]
    return pred_emoji
