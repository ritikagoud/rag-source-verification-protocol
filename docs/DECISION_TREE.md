# Source-verification decision tree

```mermaid
flowchart TD
    A[Receive question, RAG answer and retrieved passages] --> B{Are passages available, relevant and identifiable?}
    B -->|No| R[REJECT or request retrieval again]
    B -->|Yes| C[Break answer into atomic factual claims]
    C --> D[Match each claim to exact source text]
    D --> E{Any contradictions or critical unsupported claims?}
    E -->|Yes| R
    E -->|No| F{Any missing qualifiers, ambiguity, incorrect citations or omissions?}
    F -->|Yes| V[REVISE supported claims and citations]
    V --> D
    F -->|No| G{All required context verified for decision stakes?}
    G -->|No| H[Escalate or collect better sources]
    H --> B
    G -->|Yes| I[ACCEPT and document evidence]
```

**Interpretation:** Accept only after every material claim has direct evidence; revise correctable wording or citation defects and run verification again; reject when critical claims are contradicted or cannot be substantiated. Ambiguous or off-topic passages are not evidence.

For the complete eight-check protocol, failure examples, nine-step procedure, worked example and worksheet, read [the full analyst handbook](RAG_Source_Verification_Protocol.md).
