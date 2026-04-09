# download requirements
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('vader_lexicon')
nltk.download('punkt_tab')

import json
import re
import random
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.sentiment import SentimentIntensityAnalyzer

# LOAD INTENTS
def load_intents(filepath):
    with open(filepath, "r") as f:
        data = json.load(f)
    return data["intents"]

intents = load_intents("flexifit_intents.json")

memory = {"name": None}

forbidden_single_words = [
    "bye", "goodbye", "quit", "exit", "later",
    "workout", "help", "food", "calories",
    "motivation", "diet", "hi", "hello", "hey"
]

# TEXT PREPROCESSING
def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    tokens = nltk.word_tokenize(text)

    stop_words = set(stopwords.words("english"))
    tokens = [w for w in tokens if w not in stop_words]

    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(w) for w in tokens]

    return tokens

# POS TAGGING
def pos_tag_text(text):
    tokens = nltk.word_tokenize(text)
    tagged = nltk.pos_tag(tokens)
    return tagged

# SENTIMENT ANALYSIS
sia = SentimentIntensityAnalyzer()

def analyze_sentiment(text):
    score = sia.polarity_scores(text)
    if score["compound"] > 0.3:
        return "positive"
    elif score["compound"] < -0.3:
        return "negative"
    else:
        return "neutral"

# FIND INTENT
def find_intent(user_input):
    for intent in intents:
        for pattern in intent["patterns"]:
            if re.search(pattern, user_input, re.IGNORECASE):
                return intent["tag"]
    return None

# GENERATE RESPONSE
def generate_response(intent_tag, user_input):

    for intent in intents:
        if intent["tag"] == intent_tag:
            response = random.choice(intent["responses"])

            # HANDLE NAME EXTRACTION
            if intent_tag == "get_name":
                match = re.search(r"(?:my name is|i am|call me|its)\s*(\w+)", user_input, re.IGNORECASE)

                if match:
                    name = match.group(1)
                else:
                    word = user_input.strip().lower()
                    if word.isalpha() and len(word.split()) == 1 and word not in forbidden_single_words:
                        name = word
                    else:
                        return "I didn't catch your name. Try saying 'my name is Ahmed'."

                memory["name"] = name.capitalize()

                safe_name = memory["name"] if memory["name"] is not None else "friend"
                response = response.replace("{name}", safe_name)
                return response

            # MUSCLE GROUP HANDLING
            if intent_tag == "muscle_group":
                match = re.search(r"(legs|arms|back|chest|shoulders|abs)", user_input, re.IGNORECASE)
                if match:
                    group = match.group(1)
                    exercise_options = {
                        "legs": "squats, lunges, step-ups",
                        "arms": "bicep curls, tricep dips, pushups",
                        "back": "rows, pull-ups, deadlifts",
                        "chest": "pushups, bench press, chest fly",
                        "shoulders": "shoulder press, lateral raises",
                        "abs": "crunches, planks, leg raises"
                    }
                    exercise_list = exercise_options[group]
                    response = response.replace("{group}", group)
                    response = response.replace("{exercise_list}", exercise_list)

            # ALWAYS SAFE-REPLACE NAME
            if "{name}" in response:
                safe_name = memory["name"] if memory["name"] is not None else "friend"
                response = response.replace("{name}", safe_name)

            return response

    return "I'm not sure what you mean."

# MAIN CHAT LOOP
print("FlexiFit Trainer Bot – type 'exit' or 'quit' to stop.\n")

while True:
    user_input = input("You: ").strip()

    # exit immediately
    if user_input.lower() in ["exit", "quit"]:
        if memory["name"]:
            print(f"Bot: Bye {memory['name']}! Stay active!")
        else:
            print("Bot: Goodbye! Keep training hard!")
        break

    # SINGLE WORD NAME DETECTION
    if memory["name"] is None:
        word = user_input.lower()
        if word.isalpha() and len(word.split()) == 1 and word not in forbidden_single_words:
            memory["name"] = word.capitalize()
            print(f"Bot: Great to meet you, {memory['name']}! How can I help with your fitness today?")
            continue

    # sentiment + POS tagging
    sentiment = analyze_sentiment(user_input)
    pos = pos_tag_text(user_input)

    # detect intent
    intent_found = find_intent(user_input)

    if intent_found:
        reply = generate_response(intent_found, user_input)

        # add sentiment encouragement
        if sentiment == "negative":
            reply += " Remember, progress takes time. You can do this!"
        elif sentiment == "positive":
            reply += " Love the energy! Keep it going!"

        print("Bot:", reply)

    else:
        print("Bot: Sorry, I didn't really understand that. Try asking about workouts, food, or calories!")
