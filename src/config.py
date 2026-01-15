import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
DB_DIR = os.path.join(BASE_DIR, 'db')
DB_PATH = os.path.join(DB_DIR, 'caf.db')
SCHEMA_PATH = os.path.join(BASE_DIR, 'schema.sql')

QUESTIONS_FILE = os.path.join(DATA_DIR, 'definitions', 'questions.json')
TEMPLATES_DIR = os.path.join(DATA_DIR, 'templates')
