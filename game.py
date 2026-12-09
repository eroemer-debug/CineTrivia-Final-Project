import json
import random
from bst import BSTree
from hash_table import Hash_Table

class TriviaGame:
    #Constructor
    def __init__(self):
        self.bst = BSTree()
        self.hash_table = Hash_Table()
        self.score = 0
        self.streak = 0
        self.current_difficulty = 50
        self.max_streak = 0
        self.total_questions = 0
        self.correct_count = 0
        self.asked_questions = set()

    #Loads the questions from the json file into this file and then inserts them into a bst and hash table
    def load_questions(self, json_file):
        with open(json_file, 'r') as fp:
            questions = json.load(fp)

        for question in questions:
            self.bst.insert(question['difficulty_rating'], question)
            self.hash_table.insert(question['id'], question['correct_answer'])
    
    #Plays one round of the game for a user by giving them a question and telling them if they got it right or wrong
    def play_round(self):
        min_diff = max(1, self.current_difficulty - 20)
        max_diff = min(145, self.current_difficulty + 20)

        self.total_questions += 1
        questions = self.bst.search_range(min_diff, max_diff)

        available = [q for q in questions if q['id'] not in self.asked_questions]

        if not available:
            questions = self.bst.search_range(1, 145)
            available = [q for q in questions if q['id'] not in self.asked_questions]

        if not available:
            self.asked_questions.clear()
            available = self.bst.search_range(1, 145)
        

        question = random.choice(available)
        self.asked_questions.add(question['id'])

        print(f"\n--- Current Difficulty: {self.current_difficulty} | Score: {self.score} | Streak: {self.streak} ---")
        print(f"Question: {question['question']}")
        print(f"A: {question['options'][0]}")
        print(f"B: {question['options'][1]}")
        print(f"C: {question['options'][2]}")
        print(f"D: {question['options'][3]}")

        selection = input("Select an option (A, B, C, D): ").strip().upper()
        selected_answer = None

        if selection == 'A':
            selected_answer = question['options'][0]
        elif selection == 'B':
            selected_answer = question['options'][1]
        elif selection == 'C':
            selected_answer = question['options'][2]
        elif selection == 'D':
            selected_answer = question['options'][3]

        correct_answer = self.hash_table.search(question['id'])

        if selected_answer == correct_answer:
            self.score += 10 + (self.streak * 2)
            self.streak += 1
            self.correct_count += 1
            self.max_streak = max(self.max_streak, self.streak)
            self.current_difficulty = min(145, self.current_difficulty + 5)
            print("Correct!")
        else:
            self.streak = 0
            self.current_difficulty = max(1, self.current_difficulty - 5)
            print(f"Incorrect! The correct answer was: {correct_answer}")
    
    #Displays stats at the end of each game showing how the user did
    def display_stats(self):
        accuracy = (self.correct_count / self.total_questions) * 100 

        print(f"\n=============== 📊 GAME SUMMARY 📊 ================")
        print(f"Final Score: {self.score:>20}")
        print(f"Questions Answered: {self.total_questions:>13}")
        print(f"Correct Answers: {self.correct_count:>16}")
        print(f"Accuracy Rate: {accuracy:>20.1f}%")
        print(f"Longest Streak: {self.max_streak:>17}")
        print(f"Final Difficulty Level: {self.current_difficulty:>9}/145")
        print("===================================================\n")

    #Main function where the user sets the difficulty, number of rounds, and plays the game
    def main():
        game = TriviaGame()
        game.load_questions("film_questions.json")

        print("🍿 Welcome to CineTrivia! 🎬")

        user_diff = input("Enter your starting difficulty level (1-145) or press Enter for default (50): ").strip()

        if user_diff.isdigit() and 1 <= int(user_diff) <= 145:
            game.current_difficulty = int(user_diff)
        else:
            print("Invalid input. Starting game at default difficulty level of 50.")
            game.current_difficulty = 50

        rounds = input("How many rounds would you like to play? (Press Enter for 10): ").strip()

        total_rounds = int(rounds) if rounds.isdigit() else 10

        for r in range(1, total_rounds+1):
            print(f"\n=============== Round {r} of {total_rounds} ===============")
            game.play_round()
    
        game.display_stats()
            

if __name__ == "__main__":
    TriviaGame.main()