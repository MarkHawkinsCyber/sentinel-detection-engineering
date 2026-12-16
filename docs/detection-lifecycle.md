# Detection engineering lifecycle

1. **Identify risk and objective** — threat scenario, protected business process,
   candidate ATT&CK mapping and proposed analyst action.
2. **Telemetry coverage assessment** — required connector, columns, licensing,
   collection gaps, clock skew, latency and retention.
3. **Detection hypothesis** — what event sequence would distinguish concerning
   activity from normal operations?
4. **Query development** — bound by time, minimise cost, preserve useful entity
   fields and explain thresholds.
5. **Testing** — positive and negative cases in an approved lab; write down
   what was actually observed. Static checks are never proof of detection.
6. **Tuning** — precision/noise, coverage trade-offs, threshold and exclusions.
7. **Operationalisation** — severity, entity mapping, incidents, triage steps,
   owner, escalation and scheduled review.
8. **Maintenance** — monitor connector drift, alerts, false positives, ATT&CK
   changes, business changes and retire outdated rules.

## Detection review record

- Rule name / version / owner:
- Hypothesis and business risk:
- Source data coverage and latency:
- Positive / negative test cases and evidence:
- Expected and observed results:
- False-positive drivers:
- Rule timing, entity mapping and grouping:
- Alert destination / runbook owner:
- Date for next review:
