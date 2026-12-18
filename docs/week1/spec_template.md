# Alert Intake: Spec

*Copy this file to `docs/spec.md` and fill it in. Keep it short: about two pages. A coding agent will build from it, and you'll check the agent's work against it.*

**Author:** · **Date:** · **Source:** `docs/week1/analyst_brief.md`

## 1. User stories

5 to 8 stories. Each acceptance criterion is a Given/When/Then that a test can check, using a concrete input from `data/sample_alerts.jsonl` where possible.

### US-1 <short title>
**As** <role>, **I want** <capability>, **so that** <benefit>.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-1.1 | **Given** …, **when** …, **then** … | Yes: test / No: why not |

*(Repeat for each story.)*

## 2. Not verifiable as written

At least one need in the brief can't be checked by a test as stated. Quote it, say why it can't be tested, and say what would make it testable (a measurement, a rule, a user check).

## 3. Assumptions and questions for the analyst

The brief leaves some things open. For each one, write the question you'd ask Dana and the assumption you're building on until she answers.

| Question for the analyst | Assumption for now |
|---|---|
| | |

## 4. Design note

**Fixed by the team lead:** `src/triage_assistant/intake.py`, a Pydantic model `Alert`, a function `load_alerts(path)`, and the command `uv run triage-assistant intake FILE`.

**`Alert` fields**

| Field | Type | Required? | Rule |
|---|---|---|---|
| | | | |

**What `load_alerts` returns:** <type and fields>

**Example output** for the analyst (a few lines is enough):
```text
```

**Out of scope this week:** <what you're deliberately not doing>

## 5. Decision record (one ADR)

**ADR-1: <decision>**
- *Context:* <the problem and the options>
- *Decision:* <what you chose>
- *Consequences:* <what gets easier, what gets harder>

## 6. Traceability

Fill this in **after** the agent builds and you review: each criterion, the test that checks it, and whether it passes.

| Criterion | Test (file::name) | Passes? |
|---|---|---|
| US-1.1 | | |
