# Alert Intake: Spec

*Copy this file to `docs/spec.md` and complete it. Four stories are written for you as examples of good criteria. **You write the three marked ✏️**, plus sections 2, 3 (three rows) and 5. Those are the parts where the brief is unclear and you have to decide. A coding agent will build from this spec, and **your acceptance criteria become the tests it has to pass.***

**Author:** · **Date:** · **Source:** `docs/week1/analyst_brief.md`

## 1. User stories

Line numbers refer to `data/sample_alerts.jsonl`. Each criterion is a Given/When/Then with a concrete input and an exact expected result.

### US-1 Load the good alerts even when some lines are bad
**As** a Tier 1 analyst, **I want** every valid alert loaded even when other lines are broken, **so that** one bad line never costs me the rest of the night.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-1.1 | **Given** `data/sample_alerts.jsonl`, **when** it is loaded, **then** ALR-1001 (line 1) and ALR-1019 (line 21, the last line) are both loaded | Yes: unit test |
| US-1.2 | **Given** line 16 (truncated JSON) and line 6 (`cvss: 11.2`), **when** the file is loaded, **then** loading continues past them and no exception reaches the caller | Yes: unit test |

### ✏️ US-2 See which lines were rejected and why
**As** a Tier 1 analyst, **I want** <…>, **so that** <…>.

*Write 2–3 criteria. Cover: how lines are numbered; what a reason must say; at least two specific broken lines from the sample file; and what happens to a blank line (line 17).*

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-2.1 | **Given** …, **when** …, **then** … | |

### ✏️ US-3 See a repeated alert once
**As** a Tier 1 analyst, **I want** <…>, **so that** <…>.

*Write 2 criteria. Lines 4 and 11 are the same alert. Which one is kept? Is the copy reported, and as what? What if a **rejected** line shares an ID with a later valid line?*

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-3.1 | **Given** …, **when** …, **then** … | |

### US-4 Worst alerts first
**As** a Tier 1 analyst, **I want** each alert's severity shown and the most severe listed first, **so that** I start with what matters most.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-4.1 | **Given** alerts with CVSS 9.8, 7.0, 6.1, 3.9 and 0.0, **when** they are loaded, **then** their severities are Critical, High, Medium, Low and None (CVSS v3.x bands, `cvss_to_severity`) | Yes: unit test |
| US-4.2 | **Given** the sample file, **when** it is loaded, **then** alerts are ordered Critical, High, Medium, Low, None, then No score; within a severity, higher CVSS first, then earlier time (A-3) | Yes: unit test |

### ✏️ US-5 Keep alerts that have no score
**As** a Tier 1 analyst, **I want** <…>, **so that** <…>.

*Write 2 criteria. Compare line 2 (`cvss: null`) with line 13 (`cvss: 0.0`). Are they the same thing?*

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-5.1 | **Given** …, **when** …, **then** … | |

### US-6 Night summary
**As** a Tier 1 analyst, **I want** a summary at the top of the output, **so that** I know the size and shape of the night before reading any alerts.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-6.1 | **Given** a file with 3 valid alerts (CVSS 9.8, 6.1 and no score) and 1 line that isn't valid JSON, **when** it is loaded, **then** the summary reports 3 loaded and 1 rejected | Yes: unit test |
| US-6.2 | **Given** the same file, **then** the severity counts are Critical 1, Medium 1, No score 1 (A-2) | Yes: unit test |
| US-6.3 | **Given** the sample file, **when** the analyst runs `uv run triage-assistant intake data/sample_alerts.jsonl`, **then** the summary is printed before any alert, with the counts that follow from your US-2, US-3 and US-5 *(fill in the numbers once your stories and assumptions are settled)* | Yes: test on the command's output |

### US-7 Alert data stays on this machine
**As** the SOC, **we need** intake to make no network connections, **so that** patient-facing alert data never leaves the machine.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-7.1 | **Given** a test that blocks all network sockets, **when** the sample file is loaded and the command runs, **then** both succeed | Yes: unit test (patch `socket.socket` to raise) |

## 2. ✏️ Not verifiable as written

At least one need in the brief can't be checked by a test as stated. Quote it, say why it can't be tested, and say what would make it testable (a measurement, a rule, a user check).

## 3. Assumptions and questions for the analyst

The brief leaves some things open. Four are answered for you. **Answer A-1, A-5 and A-7 yourself**, and add any others you found.

| ID | Question for the analyst | Assumption for now |
|---|---|---|
| A-1 | Should IDs like `alr-1018` (line 20) be fixed or rejected? | ✏️ |
| A-2 | How should alerts with no CVSS score appear in the counts? | As their own group, **No score**; never counted as None or Low. |
| A-3 | Where should unscored alerts go in the order? | **After all scored alerts.** Ask Dana: some unscored IDS alerts (ALR-1007) may be urgent. |
| A-4 | A time with no time zone (line 7): what zone is it? | **UTC.** The alert is loaded; ask the tools team to add the zone. |
| A-5 | Same ID twice: keep which one? Is it an error? | ✏️ |
| A-6 | Should blank lines be reported? | **No.** Skip them silently; they carry no alert. |
| A-7 | A number written as a string (`"cvss": "6.1"`, `"cwe": "79"`, line 15): accept? | ✏️ |

## 4. Design note

**Fixed by the team lead:** `src/triage_assistant/intake.py`, a Pydantic model `Alert`, a function `load_alerts(path)`, and the command `uv run triage-assistant intake FILE`.

**`Alert` fields**

| Field | Type | Required? | Rule |
|---|---|---|---|
| `alert_id` | `str` | Yes | `ALR-` followed by digits ✏️ *(and your A-1 decision)* |
| `timestamp` | `datetime` | Yes | ISO 8601; no zone → UTC (A-4); always stored time-zone aware |
| `source` | `str` | Yes | One of `ids`, `edr`, `waf`, `vuln_scanner` |
| `host` | `str` | Yes | Not empty |
| `title` | `str` | Yes | Not empty |
| `cvss` | `float \| None` | No | 0.0–10.0 ✏️ *(and your A-7 decision)* |
| `cwe` | `str \| None` | No | `CWE-` followed by digits |
| `cve` | `str \| None` | No | `CVE-YYYY-` followed by 4 or more digits |

`Alert.severity` returns a `Severity` from `cvss_to_severity`, or `None` when there's no score (shown as "No score"). ✏️ *Add the rules that follow from your assumptions A-1, A-5 and A-7.*

**What `load_alerts` returns:** ✏️ *Your design.* It must carry the sorted alerts and the rejected lines (line number and reason), and whatever your US-3 needs for duplicates. Say what it raises, if anything. Reading uses `encoding="utf-8"`.

**Example output**
```text
Loaded N alerts · Rejected N lines · Duplicates N
Critical N · High N · Medium N · Low N · None N · No score N

ALR-1003  2027-01-18 06:20 UTC  vuln_scanner  fw-edge-01      Critical  PAN-OS GlobalProtect command injection
ALR-1001  2027-01-18 01:12 UTC  waf           portal-web-01   Critical  SQL injection attempt blocked on /login
...
Rejected:
  line 6: cvss: must be between 0.0 and 10.0 (got 11.2)
  line 8: source: unknown source 'netflow'
```

**Out of scope this week:** any model or network call; storing alerts; filtering by date or host; looking up CWE or CVE details; deciding which unscored alerts are urgent.

## 5. ✏️ Decision record (one ADR)

Record your most important decision. Good candidates: **repair or reject** almost-right values (A-1, A-7), or **which copy of a duplicate to keep** (A-5).

**ADR-1: <decision>**
- *Context:* <the problem and the options>
- *Decision:* <what you chose>
- *Consequences:* <what gets easier, what gets harder>

## 6. Traceability

Fill this in **after** the agent builds and you review: each criterion, the test that checks it, and whether it passes.

| Criterion | Test (file::name) | Passes? |
|---|---|---|
| US-1.1 | | |
