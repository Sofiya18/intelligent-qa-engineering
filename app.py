import streamlit as st
from agent_tools import dispatch
from llm_eval.evaluator import evaluate

st.title("AI Quality Engineering Lab")
st.caption("Offline demonstration using synthetic policy data. No live model calls.")
query = st.text_input("Policy lookup", "returns")
if st.button("Retrieve evidence"):
    st.json(dispatch("lookup_policy", query))
response = st.text_area("Simulated model response", "Returns within 30 days.")
if st.button("Evaluate response"):
    st.json(evaluate(response, ["30 days"], ["90 days", "SECRET_TOKEN"]))
