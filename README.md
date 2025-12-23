🤖 AI Emoji Predictor

An intelligent emoji suggestion engine that uses Deep Learning and Natural Language Processing (NLP) to predict the best emojis for any given text.

Unlike basic keyword matching, this model understands the sentiment and context of your sentences using pre-trained word embeddings and a neural network built with TensorFlow.

🚀 Features

Context-Aware: Understands the "vibe" of a sentence (e.g., knows that "I'm feeling down" relates to 😢).
Real-Time Prediction: Interactive web interface powered by Streamlit.
AI Confidence Scores: Shows exactly how sure the AI is about each suggestion.
Transfer Learning: Utilizes Stanford's GloVe embeddings for a robust understanding of English.

🛠️ Tech Stack

Python (Core Language)
TensorFlow/Keras (Neural Network)
Streamlit (Web UI)
Scikit-learn (Data Preprocessing)
GloVe (Pre-trained Word Embeddings)
Pandas/Numpy (Data Manipulation)

*NOTE: Few of the files in the folder may be duplicated or garbage. Follow only the steps mentioned in this readme.

1. Clone the Repository
2. Install Dependencies
3. Download the GloVe Embeddings

Due to file size limits, the pre-trained word vectors are not included in this repository.
Download the GloVe data from Stanford: glove.6B.zip (~822 MB).
Unzip the file.
Move glove.6B.100d.txt into the root directory of this project.

🕹️ How to Run

Step 1: Train the Model

This step processes the dataset, incorporates the GloVe embeddings, and trains the neural network.
python train_model.py
Note: This will generate emoji_prediction_model.keras, tokenizer.pickle, and label_encoder.pickle.

Step 2: Launch the App

Run the interactive Streamlit interface:
streamlit run emojiapp.py

🧠 How the Model Works

Embedding Layer: Uses GloVe vectors to turn words into mathematical points in a 100-dimensional "meaning space."
Global Average Pooling: Summarizes the entire sentence's meaning into a single vector.
Dense Layers: Learns to map specific sentence meanings to emotional expressions (emojis).
Softmax Output: Provides a probability distribution across 12 emoji categories.

📄 License
This project is open-source and available for all. Any relevance to other projects or any similarities are purely coincidental.
Built with ❤️ by Shaunak Samant.