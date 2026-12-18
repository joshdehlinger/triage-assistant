# Warm-up: critique a flawed spec

*Adapted for alert intake from the flawed-spec exercise in Michael Elhadad's Software Engineering with AI course (BGU), `W1/triage-spec-examples/exercises/flawed-spec.md`.*

A teammate wrote this spec for alert intake and was about to hand it to a coding agent. Before you write your own spec, find what's wrong with this one.

**Time:** 20 minutes. Work alone first; compare with a neighbour if you're in class.

**Your tasks**
1. Find at least **10 problems**. For each, write what a coding agent would have to **guess**, and what could go wrong if it guessed differently from what the analyst wanted.
2. Give each problem a category: **ambiguous**, **incomplete**, **inconsistent**, **not verifiable**, **design in the requirements**, or **missing quality concern**.
3. Name at least **2 topics the spec leaves out entirely**.

Write your answers in `docs/week1/flawed_spec_review.md` in this format:

| # | Problem (quote it) | Category | What the agent must guess / risk |
|---|---|---|---|
| 1 | "handle bad alerts properly" | ambiguous | Skip? Stop? Fix? An agent could silently drop them and the analyst never knows |

---

## Spec: Alert Intake

### Requirements

1. The tool should read the alerts file and load the alerts.
2. Bad alerts should be handled properly.
3. Alerts must be sorted by severity.
4. The tool will use the CVSS score to work out the severity.
5. Duplicates should be removed.
6. The tool must be fast.
7. Use a regex to validate every field, and store the alerts in a global list.
8. Severity should be shown in a user-friendly way.
9. Alerts without a CVSS score are low priority, so they can be skipped.
10. The output should be good enough for the analyst.

### User stories

- **US-A** As a user, I want alerts loaded so that things work.
- **US-B** As an analyst, I want the most important alerts first.
- **US-C** As a developer, I want to use regexes and a global list so that the code is simple.
- **US-D** As an analyst, I want weird input handled gracefully.
