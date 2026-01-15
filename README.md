# Context Assembly Framework (CAF)

CAF is an internal instruction-engineering framework that converts raw human input into structured, reusable, version-controlled instructions.

## Technology Stack
- **Backend**: Python 3.10+
- **UI**: Streamlit
- **Templates**: Jinja2
- **Storage**: SQLite
- **Version Control**: Git-style versioning (internal)

## Core Principles
- Domain-agnostic
- Deterministic
- No AI/ML/Optimization
- Explicit versioning and tracking

## Setup
1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   streamlit run app.py
   ```

## Directory Structure
- `src/`: Core backend logic
- `data/`: Configuration and templates
- `db/`: SQLite database storage
- `app.py`: Streamlit entry point
