# Alert Intake: Spec

**Author:** Josh Dehlinger · **Date:** 2026-12-20 · **Source:** `docs/week1/analyst_brief.md`

## 1. User stories

Line numbers refer to `data/sample_alerts.jsonl`.

### US-1 Load the good alerts even when some lines are bad
**As** a Tier 1 analyst, **I want** every valid alert loaded even when other lines are broken, **so that** one bad line never costs me the rest of the night.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-1.1 | **Given** `data/sample_alerts.jsonl`, **when** it is loaded, **then** 12 alerts are loaded, including ALR-1019 on the last line | Yes: unit test |
| US-1.2 | **Given** line 16 (truncated JSON) and line 6 (`cvss: 11.2`), **when** the file is loaded, **then** loading continues past them and no exception reaches the caller | Yes: unit test |

### US-2 See which lines were rejected and why
**As** a Tier 1 analyst, **I want** each rejected line listed with its line number and a reason, **so that** I can send it back to the tools team.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-2.1 | **Given** the sample file, **when** it is loaded, **then** exactly lines 6, 8, 9, 10, 15, 16 and 20 are rejected, numbered from 1 | Yes: unit test |
| US-2.2 | **Given** line 6 (`cvss: 11.2`), **then** its reason names the field `cvss`; **given** line 8 (`source: netflow`), **then** its reason names `source` | Yes: unit test |
| US-2.3 | **Given** a blank or whitespace-only line, **when** the file is loaded, **then** it is skipped and is neither loaded nor rejected (A-6) | Yes: unit test |
| US-2.4 | **Given** a line that is valid JSON but not an object (for example `[1, 2]`), **when** the file is loaded, **then** it is rejected with the reason "not a JSON object" | Yes: unit test |

### US-3 See a repeated alert once
**As** a Tier 1 analyst, **I want** an alert that a tool sent twice to appear once, **so that** I don't triage it twice.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-3.1 | **Given** lines 4 and 11 (both ALR-1004), **when** the file is loaded, **then** ALR-1004 appears once, from line 4, and line 11 is counted as a duplicate, not as rejected (A-5) | Yes: unit test |
| US-3.2 | **Given** a rejected line whose ID matches a later valid line, **when** the file is loaded, **then** the later line is still loaded | Yes: unit test |

### US-4 Worst alerts first
**As** a Tier 1 analyst, **I want** each alert's severity shown and the most severe listed first, **so that** I start with what matters most.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-4.1 | **Given** alerts with CVSS 9.8, 7.0, 6.1, 3.9 and 0.0, **when** they are loaded, **then** their severities are Critical, High, Medium, Low and None (CVSS v3.x bands, `cvss_to_severity`) | Yes: unit test |
| US-4.2 | **Given** the sample file, **when** it is loaded, **then** alerts are ordered Critical, High, Medium, Low, None, then No score; within a severity, higher CVSS first, then earlier time, then `alert_id` (A-3). No-score alerts are ordered by time, then `alert_id` | Yes: unit test |

### US-5 Keep alerts that have no score
**As** a Tier 1 analyst, **I want** alerts without a CVSS score kept and shown, **so that** IDS alerts, which rarely have one, aren't lost.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-5.1 | **Given** line 2 (ALR-1002, `cvss: null`), **when** the file is loaded, **then** ALR-1002 is loaded with severity "No score" | Yes: unit test |
| US-5.2 | **Given** line 13 (ALR-1012, `cvss: 0.0`), **when** the file is loaded, **then** its severity is None, not "No score" | Yes: unit test |

### US-6 Night summary
**As** a Tier 1 analyst, **I want** a summary at the top of the output, **so that** I know the size and shape of the night before reading any alerts.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-6.1 | **Given** a file with 3 valid alerts (CVSS 9.8, 6.1 and no score) and 1 line that isn't valid JSON, **when** it is loaded, **then** the summary reports 3 loaded and 1 rejected | Yes: unit test |
| US-6.2 | **Given** the same file, **then** the severity counts are Critical 1, Medium 1, No score 1 (A-2) | Yes: unit test |
| US-6.3 | **Given** the sample file, **when** the analyst runs `uv run triage-assistant intake data/sample_alerts.jsonl`, **then** the summary is printed first: 12 loaded, 7 rejected, 1 duplicate; Critical 4, High 2, Medium 1, Low 2, None 1, No score 2 | Yes: test on the command's output |

### US-7 Alert data stays on this machine
**As** the SOC, **we need** intake to make no network connections, **so that** patient-facing alert data never leaves the machine.

| ID | Acceptance criterion | Verifiable? |
|---|---|---|
| US-7.1 | **Given** a test that blocks all network sockets, **when** the sample file is loaded and the command runs, **then** both succeed | Yes: unit test (patch `socket.socket` to raise) |

## 2. Not verifiable as written

> "I'd like to be able to tell at a glance which alerts need my attention."

"At a glance" and "need my attention" have no measure, and which alerts need attention depends on Dana's judgment, not just the CVSS score (the IDS alert ALR-1007, "Outbound connection to known C2 address", has no score but sounds urgent). **To make it testable:** agree a rule (for example: Critical and High alerts are listed first and marked `!`), or a user check (Dana finds every Critical alert in a 400-alert file within 30 seconds). Deciding which unscored alerts are urgent is a classification problem, which is Week 3's job for the model.

## 3. Assumptions and questions for the analyst

| ID | Question for the analyst | Assumption for now |
|---|---|---|
| A-1 | Should IDs like `alr-1018` (line 20) be fixed or rejected? | **Rejected.** The brief gives the format `ALR-` plus digits; a wrong ID means a misconfigured tool (ADR-1). |
| A-2 | How should alerts with no CVSS score appear in the counts? | As their own group, **No score**; never counted as None or Low. |
| A-3 | Where should unscored alerts go in the order? | **After all scored alerts.** Ask Dana: some unscored IDS alerts (ALR-1007) may be urgent. |
| A-4 | A time with no time zone (line 7): what zone is it? | **UTC.** The alert is loaded; ask the tools team to add the zone. |
| A-5 | Same ID twice: keep which one? Is it an error? | **Keep the first**, count later copies as duplicates, not rejected lines. |
| A-6 | Should blank lines be reported? | **No.** Skip blank and whitespace-only lines silently; they carry no alert. |
| A-8 | A tool adds a field we don't know about: reject the line? | **No.** Unknown fields are ignored. Tools add fields over time. |
| A-7 | A number written as a string (`"cvss": "6.1"`, `"cwe": "79"`, line 15): accept? | **Rejected** (ADR-1). |

## 4. Design note

**Fixed by the team lead:** `src/triage_assistant/intake.py`, a Pydantic model `Alert`, a function `load_alerts(path)`, and the command `uv run triage-assistant intake FILE`.

**`Alert` fields**

| Field | Type | Required? | Rule |
|---|---|---|---|
| `alert_id` | `str` | Yes | Exactly `ALR-` followed by digits |
| `timestamp` | `datetime` | Yes | ISO 8601; no zone → UTC (A-4); always stored time-zone aware |
| `source` | `str` | Yes | One of `ids`, `edr`, `waf`, `vuln_scanner` |
| `host` | `str` | Yes | Not empty |
| `title` | `str` | Yes | Not empty |
| `cvss` | `float \| None` | No | 0.0–10.0, a JSON number (not a string) |
| `cwe` | `str \| None` | No | `CWE-` followed by digits |
| `cve` | `str \| None` | No | `CVE-YYYY-` followed by 4 or more digits |

`Alert.severity` returns a `Severity` from `cvss_to_severity`, or `None` when there's no score (shown as "No score"). Pydantic **strict mode** for numbers, so `"6.1"` is rejected.

**What `load_alerts` returns:** an `IntakeResult` (Pydantic model) with `alerts: list[Alert]` (sorted per US-4.2), `rejected: list[Rejected]` (`line: int`, numbered from 1, and `reason: str`), and `duplicates: list[int]` (line numbers). Reading uses `encoding="utf-8"`. `load_alerts` never raises for bad lines; only a missing or unreadable file raises.

**Command exit status:** 0 when the file was read, even if lines were rejected; non-zero only when the file can't be read.

**Example output**
```text
Loaded 12 alerts · Rejected 7 lines · Duplicates 1
Critical 4 · High 2 · Medium 1 · Low 2 · None 1 · No score 2

ALR-1003  2027-01-18 06:20 UTC  vuln_scanner  fw-edge-01      Critical  PAN-OS GlobalProtect command injection
ALR-1001  2027-01-18 01:12 UTC  waf           portal-web-01   Critical  SQL injection attempt blocked on /login
...
Rejected:
  line 6: cvss: must be between 0.0 and 10.0 (got 11.2)
  line 8: source: unknown source 'netflow'
```

**Out of scope this week:** any model or network call; storing alerts; filtering by date or host; looking up CWE or CVE details; deciding which unscored alerts are urgent.

## 5. Decision record

**ADR-1: Reject malformed values; don't repair them**
- *Context:* some lines are almost right: a lowercase ID (line 20), a score and a CWE written as strings (line 15). The tool could fix them (uppercase the ID, convert the string) or reject them.
- *Decision:* reject them, with a reason naming the field. The only repair is assuming UTC for a missing time zone (A-4), because the time is otherwise valid and losing the alert costs more.
- *Consequences:* every alert that loads matches the published format, so later weeks can trust it. Dana sees a few more rejected lines, and the tools team gets precise feedback. If repairs turn out to be safe, they can be added later in one place, without changing anything that trusts loaded alerts.

## 6. Traceability

Fill this in **after** the agent builds and you review.

| Criterion | Test (file::name) | Passes? |
|---|---|---|
| US-1.1 | | |
| US-1.2 | | |
| US-2.1 | | |
| US-2.2 | | |
| US-2.3 | | |
| US-2.4 | | |
| US-3.1 | | |
| US-3.2 | | |
| US-4.1 | | |
| US-4.2 | | |
| US-5.1 | | |
| US-5.2 | | |
| US-6.1 | | |
| US-6.2 | | |
| US-6.3 | | |
| US-7.1 | | |
