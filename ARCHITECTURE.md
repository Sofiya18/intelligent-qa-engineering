# AI quality labs architecture

```mermaid
flowchart TD
    A[Offline synthetic fixtures] --> B[Response contract evaluator]
    B --> C[Pytest regression assertions]
    B --> D[JSON evaluation report]
    E[Optional live model] --> B
    F[Question] --> G[Lexical document retrieval]
    G --> H[Optional model answer]
    I[Bug report] --> J[Model classification]
    J --> K[Allowlisted category and human review]
```

Offline checks need no credentials. Live examples require an API key and model selection. The report measures agreement with fixture expectations, not real-world model accuracy. The retrieval corpus is synthetic and the agent cannot execute external actions.

## Interview discussion

Explain why deterministic assertions are reproducible but limited, how you would measure retrieval recall and groundedness, and why human approval is required before external actions. Describe how CI artifacts support regression investigation.
