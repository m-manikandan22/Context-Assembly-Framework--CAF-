import json
from src.storage import init_db, execute_insert
from src.context_builder import ContextBuilder
from src.version_control import VersionControl

def seed_data():
    init_db()
    cb = ContextBuilder()
    vc = VersionControl()

    print("Seeding Example Context...")
    # Example Context
    ctx_answers = {
        "q_objective": "Explain how to reset a password",
        "q_audience": "End Users",
        "q_tone": "Neutral",
        "q_risk": "Low",
        "q_constraints": ["step-by-step"],
        "q_format": "Markdown list"
    }
    
    ctx_data = cb.build_context(ctx_answers)
    ctx_id = cb.save_context("Password Reset Guide", ctx_data)
    
    if ctx_id:
        print(f"Context Created: {ctx_id}")
        
        print("Seeding Example Instruction...")
        content = """# Objective
Explain how to reset a password

# Audience
End Users

# Instructions
- step-by-step

# Tone Guidelines
The tone should be **Neutral**.

# Output Format
Markdown list"""
        
        iid = vc.create_instruction(ctx_id, "Password Reset Standard", content, "Initial seed")
        print(f"Instruction Created: {iid}")
        
    print("Seeding Complete.")

if __name__ == "__main__":
    seed_data()
