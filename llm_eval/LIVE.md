# Optional live evaluation

Install with `python -m pip install -r llm_eval/requirements-live.txt`.
Set OPENAI_API_KEY securely in your local environment and OPENAI_MODEL to a model available to your API account. Run `python -m llm_eval.live` from the repository root.

This makes a billable API request. Never commit API keys. The example uses synthetic policy data, not private information. The lexical check is a narrow regression signal, not proof of factual accuracy. Live execution has not been verified. Existing CI remains offline.
