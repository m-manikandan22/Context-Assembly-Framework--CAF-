import json
import logging
from src.config import QUESTIONS_FILE

class QuestionEngine:
    def __init__(self):
        self.questions = self._load_questions()

    def _load_questions(self):
        try:
            with open(QUESTIONS_FILE, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            logging.error(f"Questions file not found at {QUESTIONS_FILE}")
            return []
        except json.JSONDecodeError:
            logging.error(f"Error decoding questions file at {QUESTIONS_FILE}")
            return []

    def get_questions_by_category(self):
        categories = {}
        for q in self.questions:
            cat = q.get('category', 'Uncategorized')
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(q)
        return categories

    def get_all_questions(self):
        return self.questions
