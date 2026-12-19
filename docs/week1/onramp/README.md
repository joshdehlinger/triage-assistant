# Python on-ramp: read, predict, run

*About 45 minutes. The goal is **reading** fluency: you'll spend this course reviewing Python that you or an agent wrote.*

For each exercise:
1. Open the file in VS Code and **read it**. Don't run it yet.
2. **Predict** every line of output and write your prediction in `docs/week1/onramp/predictions.md`.
3. **Run** it from the project folder, for example:
   ```bash
   uv run python docs/week1/onramp/ex1_hints.py
   ```
4. Mark each prediction right or wrong. For each wrong one, write one sentence on what surprised you.

Use Copilot **Ask** mode if an explanation helps ("Why does `sorted` put Low before Medium here?"). Don't ask it for the predictions; that skips the point.

| # | File | Java idea it maps to | What to watch |
|---|---|---|---|
| 1 | `ex1_hints.py` | Static types | Pylance underlines two calls in red, yet one of them still runs. Type hints are checked by the editor, not when the program runs. |
| 2 | `ex2_enums.py` | `enum` | A `StrEnum` is also a string, so default sorting is alphabetical, not by severity. |
| 3 | `ex3_pydantic.py` | A POJO with validation in the constructor | Which bad inputs Pydantic converts and which it rejects. Pylance underlines three calls; compare what it flags with what actually fails. |
| 4 | `ex4_validators.py` | Bean Validation (`@Min`, `@Pattern`) | `float \| None`, `Field(ge=, le=)` and `@field_validator`. |
| 5 | `ex5_files.py` | `Files.readAllLines`, a JSON library | JSON Lines files, `enumerate(start=1)`, `dict.get` with a default. |
| 6 | `ex6_collections.py` | Streams, `HashMap` | Comprehensions; a later key overwrites an earlier one; `setdefault` keeps the first. |
| 7 | `ex7_sorting.py` | `Comparator` | Sort keys, tuple keys, and why `None` breaks a plain sort. |
| 8 | `ex8_datetimes.py` | `Instant` vs `LocalDateTime` | Time-zone-aware vs naive datetimes. |

**Suggested Ask prompts** for the exercises Java programmers usually find hardest. Ask *after* you predict, and ask for an explanation, not the output:
- **ex3:** "Explain how this Pydantic `BaseModel` validates data when an object is created, compared with a Java class that validates in its constructor. When does Pydantic convert a value instead of rejecting it?"
- **ex4:** "Explain `float | None`, `Field(ge=0.0, le=10.0)` and `@field_validator` here, compared with Java Bean Validation (`@Min`, `@Max`, `@Pattern`)."
- **ex6:** "Explain the list comprehension, the dict loop and `setdefault` in this file, with the Java Streams or `HashMap` code that does the same thing."

**Done when:** `predictions.md` has a prediction and a right/wrong mark for every printed line, plus your surprise notes. Count your score; nobody grades it, but you'll want it for the reflection.

Several of these surprises are traps in the alert intake you're about to build. When you review the agent's code later, look for them.
