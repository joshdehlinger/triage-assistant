# Warm-up: critique a flawed spec

*Adapted for alert intake from the flawed-spec exercise in Michael Elhadad's Software Engineering with AI course (BGU), `W1/triage-spec-examples/exercises/flawed-spec.md`.*

**Scenario.** Your teammate read Dana's brief (`docs/week1/analyst_brief.md`) and wrote this spec in ten minutes. They're about to hand it to a coding agent. Before they do, check it **against the brief**: anything the agent would have to guess, or anything that contradicts what Dana asked for, will end up in the code.

**What a good requirement looks like** (from your software engineering course). Each quality matches one of the categories below:
- **Unambiguous:** one reading only. ("Properly" has many.)
- **Complete:** says what happens in every case, including the bad ones. ("Load the alerts" says nothing about broken lines.)
- **Consistent:** doesn't contradict other requirements or the stakeholder. (A rule the brief rules out is inconsistent.)
- **Verifiable:** a test or check can show whether it's met. ("Fast" can't; "under 2 s for 400 alerts" can.)
- **What, not how:** states the need and leaves the design to the designer. ("Use a regex" is a design choice.)
- Quality concerns (speed, privacy, portability) count as requirements too, and are easy to leave out. (Leaving them out is a *missing quality concern*.)

**Ambiguous or not verifiable?** If people could read it two ways, it's *ambiguous*. If everyone agrees what it means but no test could check it ("fast", "good enough"), it's *not verifiable*.

**Hint:** at least one requirement contradicts what Dana asked for. It's the most harmful kind of problem, and the easiest to miss if you only read the spec.

**Time:** 20 minutes, after reading the brief. Work alone first; compare with a neighbour if you're in class.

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
