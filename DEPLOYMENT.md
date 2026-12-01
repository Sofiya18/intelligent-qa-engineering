# Interactive AI quality lab

Run locally: python -m pip install -r requirements.txt
Then: python -m streamlit run app.py

For Streamlit Community Cloud, connect this repository, choose app.py as the entrypoint and deploy. This offline demo needs no API key. Deployment has not been performed.

The read-only dispatcher demonstrates allowlisted tools and a human-review flag; it does not implement a full approval workflow or autonomous agent. Optional live evaluation remains in llm_eval/live.py and requires OPENAI_API_KEY and OPENAI_MODEL.
