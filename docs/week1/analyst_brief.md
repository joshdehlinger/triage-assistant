# Analyst brief: alert intake

*Week 1 input. A fictional analyst describes what she needs. Your job is to turn this into a spec (`docs/spec.md`). Everything here, including the organization and the alerts, is synthetic.*

**From:** Dana Okafor, Tier 1 analyst, Security Operations Center, Harrow Point Health
**To:** the triage-assistant team

---

Every morning I get an export of overnight alerts from our tools: the intrusion detection system (IDS), the endpoint agents (EDR), the web application firewall (WAF) and the vulnerability scanner. Each tool writes one alert per line as JSON into one file. There's an example in `data/sample_alerts.jsonl`.

Right now I open that file in a text editor and scroll. It's 200 to 400 alerts on a normal night. I need a tool that reads the file and gives me something I can work from.

**What goes wrong today**

- Some lines are broken: a field is missing, a score is out of range, a date is garbage. The old script someone wrote stopped at the first bad line, so I lost the rest of the night. I need every good alert loaded even when some lines are bad, and I need to know which lines were bad and why, so I can send them back to the tools team.
- The same alert sometimes shows up twice, with the same alert ID, because a tool retried. I only want to see it once.
- I can't tell what's urgent. Alerts with a CVSS score should show their severity (Critical, High, Medium, Low, None, the usual CVSS bands), and I want the worst ones first.
- Not every alert has a CVSS score. IDS alerts usually don't. Those still need to show up; don't throw them away.

**What I'd like to see**

When I run the tool on the file, I want:
1. A short summary: how many alerts loaded, how many lines were rejected, and how many alerts are in each severity.
2. The alerts, most severe first, one per line: ID, time, source, host, severity and title.
3. The rejected lines, with the line number and the reason.

I'd like to be able to tell at a glance which alerts need my attention.

**Things you should know**

- Alert IDs look like `ALR-1042`: `ALR-` and then digits.
- The sources are `ids`, `edr`, `waf` and `vuln_scanner`. Anything else means a tool is misconfigured.
- Times are ISO 8601. Most include a time zone; a few tools leave it off.
- CWE IDs look like `CWE-79`. CVE IDs look like `CVE-2024-3400`. Both are optional.
- This is patient-facing infrastructure. **Alert data must not leave the machine.** No cloud services for this part.

**From the team lead**

So the later weeks fit together, please keep two things fixed and design the rest yourselves:
- The code lives in `src/triage_assistant/intake.py`, with a Pydantic model named `Alert` and a function `load_alerts(path)`. What `load_alerts` returns is up to you; it has to carry both the good alerts and the rejected lines.
- The analyst runs it as: `uv run triage-assistant intake data/sample_alerts.jsonl`
