import streamlit as st
import json
import logging
from src.storage import init_db, execute_query
from src.question_engine import QuestionEngine
from src.context_builder import ContextBuilder
from src.assembly_engine import AssemblyEngine
from src.version_control import VersionControl
from src.feedback import FeedbackSystem

# Initialize Logging
logging.basicConfig(level=logging.INFO)

# Initialize DB
init_db()

# Initialize Modules
qe = QuestionEngine()
cb = ContextBuilder()
ae = AssemblyEngine()
vc = VersionControl()
fs = FeedbackSystem()

st.set_page_config(page_title="Context Assembly Framework", layout="wide")

st.title("Context Assembly Framework (CAF)")

# Sidebar Navigation
page = st.sidebar.selectbox("Navigation", ["Context Builder", "Instruction Assembly", "History & Feedback"])

if page == "Context Builder":
    st.header("Step 1: Build Context")
    
    with st.form("context_form"):
        st.subheader("Context Questions")
        categories = qe.get_questions_by_category()
        
        user_answers = {}
        
        for category, questions in categories.items():
            st.markdown(f"**{category}**")
            for q in questions:
                label = q['question_text']
                qid = q['id']
                if q['required']:
                    label += " *"
                
                if q['input_type'] == 'text':
                    user_answers[qid] = st.text_input(label, key=qid)
                elif q['input_type'] == 'select':
                    user_answers[qid] = st.selectbox(label, q.get('options', []), key=qid)
                elif q['input_type'] == 'multiselect':
                    user_answers[qid] = st.multiselect(label, q.get('options', []), key=qid)
        
        context_name = st.text_input("Context Name", value="New Context")
        
        submitted = st.form_submit_button("Generate Context")
        
        if submitted:
            # Basic validation
            valid = True
            for q in qe.get_all_questions():
                if q['required'] and not user_answers.get(q['id']):
                    st.error(f"Missing required field: {q['question_text']}")
                    valid = False
            
            if valid:
                context_data = cb.build_context(user_answers, context_name)
                cid = cb.save_context(context_name, context_data)
                if cid:
                    st.success(f"Context saved successfully! ID: {cid}")
                    st.session_state['current_context_id'] = cid
                    st.json(context_data)
                else:
                    st.error("Failed to save context.")

elif page == "Instruction Assembly":
    st.header("Step 2: Assemble Instruction")
    
    # Load available contexts
    contexts = execute_query("SELECT id, name, created_at FROM contexts ORDER BY created_at DESC")
    context_options = {c['name'] + f" ({c['id'][:8]}...)": c['id'] for c in contexts}
    
    if not context_options:
        st.warning("No contexts found. Please go to 'Context Builder' first.")
    else:
        selected_context_name = st.selectbox("Select Context", list(context_options.keys()))
        selected_context_id = context_options[selected_context_name]
        
        # Load context data
        ctx_row = execute_query("SELECT data FROM contexts WHERE id = ?", (selected_context_id,), one=True)
        if ctx_row:
            context_data = json.loads(ctx_row['data'])
            st.info(f"Loaded Context: {selected_context_name}")
            with st.expander("View Context Data"):
                st.json(context_data)
                
            # Template Selection
            templates = ae.get_templates()
            selected_template = st.selectbox("Select Template", templates)
            
            if st.button("Assemble Instruction"):
                instruction_content = ae.assemble(context_data, selected_template)
                st.session_state['generated_instruction'] = instruction_content
                st.success("Instruction assembled!")
            
            if 'generated_instruction' in st.session_state:
                st.subheader("Preview")
                st.text_area("Content", st.session_state['generated_instruction'], height=300)
                
                # Save Instruction / Version
                st.divider()
                st.subheader("Save Version")
                
                # Check if this context already has an instruction linked? 
                # For simplicity, treating each save as a new instruction or allowing to append to existing instructions would be complex.
                # Let's simple: Create New Instruction
                
                instr_name = st.text_input("Instruction Name", value=f"Instr for {selected_context_name}")
                change_desc = st.text_input("Change Description", value="Initial assembly")
                
                if st.button("Save to Version Control"):
                    iid = vc.create_instruction(selected_context_id, instr_name, st.session_state['generated_instruction'], change_desc)
                    if iid:
                        st.success(f"Instruction saved! ID: {iid}")
                    else:
                        st.error("Failed to save instruction.")

elif page == "History & Feedback":
    st.header("History & Feedback")
    
    # Load Instructions
    instructions = execute_query("SELECT id, name FROM instructions ORDER BY created_at DESC")
    instr_options = {i['name']: i['id'] for i in instructions}
    
    if not instr_options:
        st.info("No instructions found.")
    else:
        sel_instr_name = st.selectbox("Select Instruction", list(instr_options.keys()))
        sel_instr_id = instr_options[sel_instr_name]
        
        # Show Version History
        versions = vc.get_history(sel_instr_id)
        st.subheader(f"Version History: {sel_instr_name}")
        
        for v in versions:
            with st.expander(f"Version {v['version_number']} - {v['timestamp']}"):
                st.markdown(f"**Change:** {v['change_description']}")
                st.text_area("Content", v['content'], key=f"v_content_{v['id']}", height=150)
                
                # Feedback Form per version
                st.markdown("---")
                st.write("**Leave Feedback**")
                with st.form(key=f"feed_v_{v['id']}"):
                    rating = st.slider("Rating", 1, 5, 3, key=f"rate_{v['id']}")
                    comments = st.text_input("Comments", key=f"comm_{v['id']}")
                    tags = st.multiselect("Tags", ["Accurate", "Too Long", "Unclear", "Perfect"], key=f"tags_{v['id']}")
                    
                    if st.form_submit_button("Submit Feedback"):
                        fs.add_feedback(sel_instr_id, v['id'], rating, tags, comments)
                        st.success("Feedback recorded.")
        
        # Show Feedback History
        st.subheader("Feedback Log")
        feedbacks = fs.get_feedback(sel_instr_id)
        if feedbacks:
            for f in feedbacks:
                st.warning(f"Rating: {f['rating']} | Tags: {f['tags']} | Comment: {f['comments']}")
        else:
            st.info("No feedback yet.")

# Simple footer
st.markdown("---")
st.caption("Context Assembly Framework (CAF) v1.0 - Local | Offline | Deterministic")
