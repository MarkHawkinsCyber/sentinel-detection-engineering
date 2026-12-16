# Sign-in success after repeated failures

**Source:** `SigninLogs` · **Suggested severity:** Medium · **Indicative ATT&CK:** T1110

**Hypothesis / alert condition:** Five or more failures, then success from same account and IP within 15 minutes.

**Required telemetry:** The connector must populate `SigninLogs`; confirm completeness and latency. Use [query.kql](query.kql) to inspect results before creating a scheduled analytics rule.

**Triage:** Confirm IP ownership, sign-in error types, MFA/conditional access, device and downstream session behavior.

**Common false positives / benign cases:** Password resets, forgotten credentials, automated clients, mobile sign-in retry cycles.

**Recommended rule settings (lab starting point):** Run every 15 minutes, query previous 60 minutes; design grouping or suppression to avoid duplicate alert storms from overlapping lookback windows.

**What to validate:** Compare to known benign events, approved synthetic positives, sample volumes, ingestion delay, field population and analyst usefulness. Consult [validation plan](../../docs/validation-plan.md).

**Deployment:** Manually build a scheduled analytics rule in Sentinel after testing. `metadata.json` is **not** a deployable Sentinel rule definition. Avoid auto-blocking or auto-disabling identities from these heuristics.
