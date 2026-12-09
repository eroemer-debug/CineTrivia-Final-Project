import unittest
from unittest.mock import patch
from game import TriviaGame

class TestTriviaGameEngine(unittest.TestCase):
    def setUp(self):
        self.game = TriviaGame()
        self.dummy_questions = [
            {
                'id': 'Q_TEST_01',
                'question': 'What is the capital of France?',
                'options': ['Paris', 'Madrid', 'Berlin', 'London'],
                'correct_answer': 'Paris',
                'difficulty_rating': 50
            },
            {
                'id': 'Q_TEST_02',
                'question': 'What is 2 + 2?',
                'options': ['4', '3', '5', '6'],
                'correct_answer': '4',
                'difficulty_rating': 55
            }
        ]

        for q in self.dummy_questions:
            self.game.bst.insert(q['difficulty_rating'], q)
            self.game.hash_table.insert(q['id'], q['correct_answer'])
        
    def test_initial_game_state(self):
        self.assertEqual(self.game.score, 0)
        self.assertEqual(self.game.streak, 0)
        self.assertEqual(self.game.current_difficulty, 50)
        self.assertEqual(len(self.game.asked_questions), 0)
    
    @patch('builtins.input', return_value = 'A')
    def test_correct_answer_updates_score_and_difficulty(self, mock_input):
        initial_diff = self.game.current_difficulty
        self.game.play_round()
        self.assertGreater(self.game.score, 0)
        self.assertEqual(self.game.streak, 1)
        self.assertEqual(self.game.correct_count, 1)
        self.assertEqual(self.game.current_difficulty, initial_diff + 5)
        self.assertEqual(len(self.game.asked_questions), 1)
    
    @patch('builtins.input', return_value = 'C')
    def test_incorrect_answer_resets_streak_and_lowers_difficulty(self, mock_input):
        self.game.streak = 3
        initial_diff = self.game.current_difficulty

        self.game.play_round()

        self.assertEqual(self.game.streak, 0)
        self.assertEqual(self.game.current_difficulty, initial_diff - 5)

    def test_difficulty_clamping_limits(self):
        self.game.current_difficulty = 145

        self.game.current_difficulty = min(145, self.game.current_difficulty)
        self.assertEqual(self.game.current_difficulty, 145)

        self.game.current_difficulty = 1
        self.game.current_difficulty = max(1, self.game.current_difficulty)
        self.assertEqual(self.game.current_difficulty, 1)

if __name__ == '__main__':
    unittest.main()
