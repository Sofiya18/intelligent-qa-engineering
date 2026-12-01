"""Optional live model evaluation. Run from repository root."""
import os
import json
from openai import OpenAI
from llm_eval.evaluator import evaluate

def main():
    model = os.environ["OPENAI_MODEL"]
    client = OpenAI(timeout=30.0, max_retries=1)
    response = client.responses.create(
        model=model,
        instructions="Answer only from this policy: returns are accepted within 30 days.",
        input="How long do I have to return an item?",
        max_output_tokens=300,
    )
    result = evaluate(response.output_text, ["30 days"], ["90 days"])
    print(json.dumps(result))
    return 0 if result["passed"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
