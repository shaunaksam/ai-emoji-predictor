import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense

# ---- 1️⃣ Load dataset ----
df = pd.read_csv("emoji_5.csv")  # CSV with columns: 'text', 'emoji'

# ---- 2️⃣ Encode emojis ----
le = LabelEncoder()
df['label'] = le.fit_transform(df['emoji'])

# ---- 3️⃣ Tokenize text ----
tokenizer = Tokenizer(num_words=5000, oov_token="<OOV>")
tokenizer.fit_on_texts(df['text'])
X = tokenizer.texts_to_sequences(df['text'])
max_len = 30
X = pad_sequences(X, maxlen=max_len, padding='post')

y = df['label'].values
num_classes = len(le.classes_)

# ---- 4️⃣ Build tiny model ----
model = Sequential()
model.add(Embedding(input_dim=5000, output_dim=16, input_length=max_len))
model.add(LSTM(32))
model.add(Dense(num_classes, activation='softmax'))

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
model.summary()

# ---- 5️⃣ Train ----
model.fit(X, y, epochs=1000, batch_size=4, verbose=1)

# ---- 6️⃣ Save everything ----
model.save("emoji_predictor_model_5.keras")

with open("tokenizer_5.pkl", "wb") as f:
    pickle.dump(tokenizer, f)

with open("label_encoder_5.pkl", "wb") as f:
    pickle.dump(le, f)

print("✅ Training complete! Model, tokenizer, and label encoder saved.")
