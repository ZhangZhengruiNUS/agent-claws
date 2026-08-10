---
name: decision-forge
description: Stress-test a plan, design, or requirements set through a one-question-at-a-time interview while recording confirmed domain terms and durable decisions in project docs. Use when the user asks to grill, challenge, clarify, or sharpen an idea and wants the resulting understanding preserved.
---

# Decision Forge

Do not implement the resulting plan until the user confirms shared understanding. Use the user's language for questions and the repository's established language for documents.

## Workflow

1. Read relevant code, documents, `CONTEXT.md`, `CONTEXT-MAP.md`, and existing ADRs before asking questions. Investigate discoverable facts instead of asking the user.
2. Identify contradictions, undefined terms, hidden assumptions, decision dependencies, and edge cases. Order the unresolved decisions so each answer enables the next.
3. Ask exactly one decision question at a time. Include a recommended answer, its reason, and the most important trade-off, then wait for the user's response.
4. Treat the user's answer as confirmed only when it is unambiguous. If it changes an earlier decision or reveals another dependency, surface the conflict and revise the remaining question order.
5. Record each confirmed domain term or durable decision immediately using the rules below. Never record speculation as settled fact.
6. When no blocking decision remains, summarize the confirmed decisions, changed documents, and open questions. Ask whether shared understanding has been reached; continue interviewing if the user says no.

If the user pauses, report the current decisions and unresolved questions without forcing closure.

## Domain language

If `CONTEXT-MAP.md` exists, follow it to the relevant context; otherwise use a root `CONTEXT.md`, creating it only after the first term is confirmed.

Record only project-specific concepts, each with a precise one- or two-sentence definition:

```markdown
**Canonical Term**:
Definition.
_Avoid_: Ambiguous synonym, overloaded term
```

Challenge wording that conflicts with the existing glossary or code. Keep implementation details and general programming terms out of `CONTEXT.md`.

## Decision records

Create an ADR only when the decision is hard to reverse, surprising without context, and based on a real trade-off. Store it as the next sequential `docs/adr/NNNN-slug.md` containing a title and one to three sentences that state the context, decision, and reason.
