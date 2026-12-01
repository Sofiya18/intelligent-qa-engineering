# Applied AI quality labs

- agent.py: bounded LLM triage, with human review and allowlisted categories; no external actions.
- rag.py: lexical retrieval over two synthetic documents, optional live answer generation.
- llm_eval/test_security.py: simulated secret leakage regression cases.
- Dockerfile: containerized offline test runner.

Install dependencies: python -m pip install -r llm_eval/requirements-live.txt.
For live examples set OPENAI_API_KEY and OPENAI_MODEL locally. API usage may cost money. Run python agent.py or import rag.answer.
For offline tests run python -m pytest llm_eval -q.
For Docker run docker build -t ai-quality-labs . then docker run --rm ai-quality-labs.

AI-assisted portfolio prototypes, not production systems. Live calls, container builds and CI results have not been verified. Lexical retrieval and security checks are limited; cloud deployment is not configured.
