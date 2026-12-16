# Microsoft Entra password spray candidate

**Source:** `SigninLogs` · **Suggested severity:** Medium · **Indicative ATT&CK:** T1110.003

**Hypothesis / alert condition:** At least 15 failed sign-ins across 5 accounts per source IP in a 10-minute bucket.

**Required telemetry:** The connector must populate `SigninLogs`; confirm completeness and latency. Use [query.kql](query.kql) to inspect results before creating a scheduled analytics rule.

**Triage:** Validate IP reputation, account diversity, error codes, conditional access, MFA and user context. Correlate success from same source.

**Common false positives / benign cases:** Shared egress, misconfigured applications, testing and legitimate user mistakes.

**Recommended rule settings (lab starting point):** Run every 10 minutes, query previous 60 minutes; design grouping or suppression to avoid duplicate alert storms from overlapping lookback windows.

**What to validate:** Compare to known benign events, approved synthetic positives, sample volumes, ingestion delay, field population and analyst usefulness. Consult [validation plan](../../docs/validation-plan.md).

**Deployment:** Manually build a scheduled analytics rule in Sentinel after testing. `metadata.json` is **not** a deployable Sentinel rule definition. Avoid auto-blocking or auto-disabling identities from these heuristics.
