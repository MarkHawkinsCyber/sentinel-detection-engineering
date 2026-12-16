# Repeated Windows logon failures to a host

**Source:** `SecurityEvent` · **Suggested severity:** Medium · **Indicative ATT&CK:** T1110

**Hypothesis / alert condition:** At least 12 4625 events from one IP to one host per 10-minute bucket.

**Required telemetry:** The connector must populate `SecurityEvent`; confirm completeness and latency. Use [query.kql](query.kql) to inspect results before creating a scheduled analytics rule.

**Triage:** Review 4625 logon types, target accounts, host role, source origin and neighboring successful 4624 events.

**Common false positives / benign cases:** Monitoring tools, forgotten service passwords, stale scheduled tasks, authorized password tests.

**Recommended rule settings (lab starting point):** Run every 10 minutes, query previous 60 minutes; design grouping or suppression to avoid duplicate alert storms from overlapping lookback windows.

**What to validate:** Compare to known benign events, approved synthetic positives, sample volumes, ingestion delay, field population and analyst usefulness. Consult [validation plan](../../docs/validation-plan.md).

**Deployment:** Manually build a scheduled analytics rule in Sentinel after testing. `metadata.json` is **not** a deployable Sentinel rule definition. Avoid auto-blocking or auto-disabling identities from these heuristics.
