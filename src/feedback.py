import json
from src.storage import execute_insert, execute_query

class FeedbackSystem:
    def __init__(self):
        pass

    def add_feedback(self, instruction_id, version_id, rating, tags, comments):
        execute_insert(
            "INSERT INTO feedback (instruction_id, version_id, rating, tags, comments) VALUES (?, ?, ?, ?, ?)",
            (instruction_id, version_id, rating, json.dumps(tags), comments)
        )

    def get_feedback(self, instruction_id):
        return execute_query(
            "SELECT * FROM feedback WHERE instruction_id = ? ORDER BY created_at DESC",
            (instruction_id,)
        )
