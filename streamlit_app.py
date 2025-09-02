import os, json
import streamlit as st
from ollama import Client
from prompts import build_finance_prompt, build_budget_summary_prompt

# Env vars
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma3")

# Init
st.set_page_config(page_title="FinPal - Finance Chatbot", page_icon="💸")
client = Client(host=OLLAMA_HOST)

st.title("💸 Jarvis – Personal Finance Chatbot")
st.caption("Intelligent guidance for savings, taxes, and investments.")

tabs = st.tabs(["Chat", "Budget Summary"])

# --- Chat tab ---
with tabs[0]:
    persona = st.selectbox("Persona", ["student", "professional"])
    question = st.text_area("Ask your finance question")
    if st.button("Get Advice", type="primary"):
        prompt = build_finance_prompt(question, persona)
        response = client.generate(model=OLLAMA_MODEL, prompt=prompt)
        st.markdown("**Answer:**")
        st.write(response["response"])
        with st.expander("Debug (Prompt)"):
            st.code(prompt)

# --- Budget tab ---
with tabs[1]:
    income = st.number_input("Monthly income", min_value=0.0, step=100.0, value=50000.0)
    goal = st.number_input("Savings goal", min_value=0.0, step=100.0, value=10000.0)
    expenses_json = st.text_area("Expenses JSON", value=json.dumps({
        "rent":15000, "groceries":6000, "transport":3000, "utilities":2500
    }, indent=2))

    persona2 = st.selectbox("Persona (budget)", ["student", "professional"], key="p2")
    if st.button("Summarize Budget", type="primary"):
        try:
            expenses = json.loads(expenses_json)
            prompt = build_budget_summary_prompt(income, expenses, goal, persona2)
            response = client.generate(model=OLLAMA_MODEL, prompt=prompt)
            st.markdown("**Budget Summary:**")
            st.write(response["response"])
            with st.expander("Debug (Prompt)"):
                st.code(prompt)
        except Exception as e:
            st.error(f"Invalid expenses JSON: {e}")
