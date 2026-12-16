# Microsoft Entra role membership change

**Source:** `AuditLogs` · **Suggested severity:** High · **Indicative ATT&CK:** T1098.003

**Hypothesis / alert condition:** Every matching audit event; suppress approved change records after validation.

**Required telemetry:** The connector must populate `AuditLogs`; confirm completeness and latency. Use [query.kql](query.kql) to inspect results before creating a scheduled analytics rule.

**Triage:** Determine actor, role, target, PIM/approval/ticket, source session and any other anomalous Entra activity.

**Common false positives / benign cases:** Approved PIM activations, joiner-mover-leaver administration, identity governance.

**Recommended rule settings (lab starting point):** Run every 15 minutes, query previous 60 minutes; design grouping or suppression to avoid duplicate alert storms from overlapping lookback windows.

**What to validate:** Compare to known benign events, approved synthetic positives, sample volumes, ingestion delay, field population and analyst usefulness. Consult [validation plan](../../docs/validation-plan.md).

**Deployment:** Manually build a scheduled analytics rule in Sentinel after testing. `metadata.json` is **not** a deployable Sentinel rule definition. Avoid auto-blocking or auto-disabling identities from these heuristics.
