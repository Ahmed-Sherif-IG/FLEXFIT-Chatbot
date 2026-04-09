# FlexiFit AI Chatbot (Python / NLP / JSON)

## Overview
FlexiFit is an intelligent fitness chatbot developed in Python that simulates a virtual personal trainer. The chatbot interacts with users through natural language, providing workout advice, diet suggestions, calorie information, and motivational support.

The system is designed using Natural Language Processing (NLP) techniques combined with rule-based intent detection. It uses a structured JSON dataset to define conversational patterns and responses, allowing the chatbot to dynamically understand user input and generate personalised replies.

This project demonstrates key concepts in AI, text processing, and conversational system design, making it a strong introduction to intelligent systems and chatbot development.

---

## Features

- 🤖 Conversational chatbot interface  
- 🏋️ Workout recommendations and fitness advice  
- 🥗 Healthy diet and meal suggestions  
- 🔥 Calorie-related guidance  
- 💪 Motivation and encouragement system  
- 🧠 Natural Language Processing (NLP):
  - Tokenisation  
  - Lemmatisation  
  - Stopword removal  
- 🎯 Regex-based intent recognition  
- 🧾 JSON-driven dataset for flexible responses  
- 👤 User personalisation (remembers name)  
- 😊 Sentiment analysis for adaptive responses  
- 🧩 Dynamic responses using placeholders (e.g., {name}, {group})  

---

## Technologies Used

- **Python**
- **NLTK (Natural Language Toolkit)**
- JSON (intent storage)
- Regular Expressions (regex)
- Jupyter Notebook

---

## How It Works

The chatbot follows a modular NLP pipeline:

- User input is preprocessed through steps such as lowercasing, punctuation removal, tokenisation, and lemmatisation :contentReference[oaicite:0]{index=0}  
- The system uses regex-based pattern matching to detect the correct intent from a predefined JSON dataset :contentReference[oaicite:1]{index=1}  
- Each intent contains patterns and multiple responses, allowing flexible and natural interactions  
- A memory system stores user-specific data such as their name for personalised responses  
- Sentiment analysis detects whether the user input is positive or negative and adjusts responses accordingly  

The chatbot processes input by:
1. Cleaning and preprocessing text  
2. Matching input to an intent using regex  
3. Selecting a random response  
4. Replacing placeholders (e.g., name, muscle group)  
5. Returning a personalised reply  

---

## How to Run

1. Install Python (3.x recommended)  
2. Install required libraries:
   ```bash
   pip install nltk