import uuid
import logging
from src.storage import execute_insert, execute_query

class VersionControl:
    def __init__(self):
        pass

    def create_instruction(self, context_id, name, content, change_description="Initial creation"):
        instruction_id = str(uuid.uuid4())
        
        # Insert instruction record
        execute_insert(
            "INSERT INTO instructions (id, context_id, name) VALUES (?, ?, ?)",
            (instruction_id, context_id, name)
        )
        
        # Create first version
        self.create_version(instruction_id, content, change_description, update_current=True)
        
        return instruction_id

    def create_version(self, instruction_id, content, change_description, update_current=True):
        # Get next version number
        last_ver = execute_query(
            "SELECT MAX(version_number) as max_ver FROM versions WHERE instruction_id = ?",
            (instruction_id,), one=True
        )
        next_ver = (last_ver['max_ver'] or 0) + 1 if last_ver else 1

        version_id = execute_insert(
            "INSERT INTO versions (instruction_id, version_number, content, change_description) VALUES (?, ?, ?, ?)",
            (instruction_id, next_ver, content, change_description)
        )

        if update_current:
            execute_insert(
                "UPDATE instructions SET current_version_id = ? WHERE id = ?",
                (version_id, instruction_id)
            )

        return version_id

    def get_history(self, instruction_id):
        return execute_query(
            "SELECT * FROM versions WHERE instruction_id = ? ORDER BY version_number DESC",
            (instruction_id,)
        )

    def get_instruction(self, instruction_id):
        return execute_query(
            "SELECT * FROM instructions WHERE id = ?", (instruction_id,), one=True
        )

    def get_version_content(self, version_id):
         ver = execute_query(
            "SELECT content FROM versions WHERE id = ?", (version_id,), one=True
        )
         return ver['content'] if ver else None
