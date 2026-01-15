import uuid
from src.storage import execute_insert, execute_query

class VariantGenerator:
    def __init__(self):
        pass

    def create_variant(self, parent_instruction_id, content, variant_type="structure_variant"):
        variant_id = str(uuid.uuid4())
        execute_insert(
            "INSERT INTO variants (id, parent_instruction_id, content, variant_type) VALUES (?, ?, ?, ?)",
            (variant_id, parent_instruction_id, content, variant_type)
        )
        return variant_id

    def get_variants(self, parent_instruction_id):
        return execute_query(
            "SELECT * FROM variants WHERE parent_instruction_id = ?",
            (parent_instruction_id,)
        )
