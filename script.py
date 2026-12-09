import json
import requests
import html
import time
import random

formatted_questions = []

#50 questions for easy difficulty
url_easy = "https://opentdb.com/api.php?amount=50&category=11&difficulty=easy&type=multiple"
response_easy = requests.get(url_easy)
raw_data_easy = response_easy.json()

easy_rating = 0
#50 questions for easy difficulty
for item in raw_data_easy.get('results', []):
    q_text = html.unescape(item['question'])
    correct = html.unescape(item['correct_answer'])
    options = [html.unescape(opt) for opt in item['incorrect_answers']] + [correct]
    random.shuffle(options)

    easy_rating += 1

    formatted_questions.append({
        'id': f"Q_FILM_{easy_rating:03d}",
        'question': q_text,
        'options': options,
        'correct_answer': correct,
        'difficulty_rating': easy_rating
    })

#50 questions for medium difficulty
time.sleep(6)
url_medium = "https://opentdb.com/api.php?amount=50&category=11&difficulty=medium&type=multiple"
response_medium = requests.get(url_medium)
raw_data_medium = response_medium.json()


medium_rating = 50
for item in raw_data_medium.get('results', []):
    q_text = html.unescape(item['question'])
    correct = html.unescape(item['correct_answer'])
    options = [html.unescape(opt) for opt in item['incorrect_answers']] + [correct]
    random.shuffle(options)

    medium_rating += 1
    
    formatted_questions.append({
        'id': f"Q_FILM_{medium_rating:03d}",
        'question': q_text,
        'options': options,
        'correct_answer': correct,
        'difficulty_rating': medium_rating
    })

#45 questions for hard difficulty
time.sleep(6)
url_hard = "https://opentdb.com/api.php?amount=45&category=11&difficulty=hard&type=multiple"
response_hard = requests.get(url_hard)
raw_data_hard = response_hard.json()

hard_rating = 100
for item in raw_data_hard.get('results', []):
    q_text = html.unescape(item['question'])
    correct = html.unescape(item['correct_answer'])
    options = [html.unescape(opt) for opt in item['incorrect_answers']] + [correct]
    random.shuffle(options)

    hard_rating += 1

    formatted_questions.append({
        'id': f"Q_FILM_{hard_rating:03d}",
        'question': q_text,
        'options': options,
        'correct_answer': correct,
        'difficulty_rating': hard_rating
    })

with open("film_questions.json", "w") as fp:
    json.dump(formatted_questions, fp, indent = 4)