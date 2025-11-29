# app.py
import streamlit as st
from hr_agent import HRAgent
from policies import POLICIES

# Page setup
st.set_page_config(
    page_title="HR Assistant",
    page_icon="🤖",
    layout="wide"
)

# Title
st.title("🤖 HR Assistant Agent")
st.write("Ask me anything about company policies, leave, benefits, and more!")

# Initialize agent
agent = HRAgent()

# Sidebar
with st.sidebar:
    st.header("📋 Knowledge Base")
    
    # Display policies
    for key, policy in POLICIES.items():
        with st.expander(f"📄 {policy['title']}"):
            st.write(policy['content'])

# Main chat area
st.subheader("💬 Ask Your Question")
user_question = st.text_input("Type your question here:")

if user_question:
    st.write("---")
    with st.spinner("Thinking..."):
        response = agent.generate_response(user_question)
    
    st.success(response)
    
    # Show used policies
    relevant = agent.search_policies(user_question)
    if relevant:
        st.write("**Policies used:**")
        for p in relevant:
            st.write(f"- {p['title']}")