# LLM Response Evaluation — Python / Pytest

A small, independent AI-assisted portfolio demonstration of deterministic response contracts. Fixtures simulate model outputs for policy grounding, unsupported claims, refusal behavior and secret leakage. No live model or API key is required.

## Run locally

```bash
python -m pip install pytest
python -m pytest llm_eval -q
```

## Design

Fixture response → normalization → required/forbidden phrase checks → diagnostic result → pytest regression assertion.

These checks are lexical proxies, not semantic hallucination detection or comprehensive security validation. They do not measure actual model behavior. Next steps: live provider adapter, evidence-based evaluation, adversarial dataset and human-reviewed metrics.
