# RAG Source Verification Protocol

An analyst-friendly, practical protocol for checking whether a **Retrieval-Augmented Generation (RAG)** answer is supported by the passages the system retrieved.

## Contents

| File | Purpose |
|---|---|
| [Full analyst handbook](docs/RAG_Source_Verification_Protocol.md) | Eight verification checks, failure examples and corrections, nine-step procedure, review worksheet, worked example, and decision rules |
| [Decision tree](docs/DECISION_TREE.md) | Mermaid flow diagram that guides accept / revise / reject decisions |
| [Verification worksheet](docs/VERIFICATION_WORKSHEET.md) | Copyable template for audit records |
| [Document build workflow](.github/workflows/build-documents.yml) | Produces editable Word and PDF derivatives as downloadable Actions artifacts |

## How analysts use the protocol

1. Collect the exact question, answer, source passages and citation identifiers.
2. Remove off-topic material and flag ambiguous, outdated or contradictory passages.
3. Split the answer into one factual claim per row.
4. For each claim, locate a supporting quotation; check numbers, scope, qualifications, inference and citation accuracy.
5. Scan the complete source set for omitted warnings, exceptions or conflicts.
6. Mark each claim supported, unsupported or contradicted. Escalate high-stakes ambiguity.
7. **Accept** only if material claims pass; **revise and recheck** fixable answers; **reject** answers with critical unsupported or contradicted claims.
8. Record the evidence, decision and reviewer notes in the worksheet.
