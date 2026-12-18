# Review exercise: find what's wrong with an agent's code

*Adapted from the Week 1 lab of Michael Elhadad's Software Engineering with AI course (BGU): accept an agent-authored change, then find what's wrong with it.*

A teammate gave a coding agent a one-line prompt ("write the alert intake from the analyst brief") and committed the result: `seeded_intake.py`. The agent also wrote `test_seeded_intake.py`, and **every test passes**. Check:

```bash
uv run pytest docs/week1/review
```

The code has **several real defects** measured against `docs/week1/analyst_brief.md`. Some break what the analyst asked for; some are Python traps from the on-ramp; one only bites on Windows.

**Part 1: reading only (20 min).** Don't run anything, don't add prints, don't ask Copilot. Read `seeded_intake.py` against the brief and list each defect in `docs/week1/review/findings.md`:

| # | Line(s) | Defect | Which part of the brief it breaks | How you'd show it with a test |
|---|---|---|---|---|

At the end of Part 1, write down how many you found: **Reading only: N defects.**

**Part 2: tools allowed (15 min).** Now run things, use the on-ramp exercises, and ask Copilot in **Ask** mode ("What's wrong with `load_alerts` against this brief?"). Add any new defects to the table, marked *found in Part 2*, and note which ones Copilot found and which it missed.

**Part 3: prove one (10 min).** Pick one defect and write a failing test for it in `test_seeded_intake.py`. Run it and see it fail. Don't fix the code; the failing test is the deliverable.

Why the tests all pass: they check what the agent thought of, not what the analyst needs. That gap is what your spec and your review are for. We'll repeat this exercise later in the course on a new change and compare your numbers.
