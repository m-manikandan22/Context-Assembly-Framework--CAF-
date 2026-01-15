import json
import uuid
import logging
from src.storage import execute_insert

class ContextBuilder:
    def __init__(self):
        pass

    def build_context(self, user_answers, name="New Context"):
        """
        Normalizes user answers into a standard context object.
        user_answers: dict mapping question_id to answer value.
        """
        context_data = {
            "objective": user_answers.get('q_objective', ''),
            "audience": user_answers.get('q_audience', ''),
            "tone": user_answers.get('q_tone', 'Neutral'),
            "constraints": user_answers.get('q_constraints', []),
            "output_format": user_answers.get('q_format', ''),
            "risk_level": user_answers.get('q_risk', 'Low'),
            "raw_answers": user_answers # specific requirements might want this separated, but keeping for traceability
        }
        
        return context_data

    def save_context(self, name, context_data):
        context_id = str(uuid.uuid4())
        try:
            execute_insert(
                "INSERT INTO contexts (id, name, data) VALUES (?, ?, ?)",
                (context_id, name, json.dumps(context_data))
            )
            return context_id
        except Exception as e:
            logging.error(f"Failed to save context: {e}")
            return None
