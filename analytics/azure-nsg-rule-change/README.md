# Azure network security group rule write

**Source:** `AzureActivity` · **Suggested severity:** Medium · **Indicative ATT&CK:** T1562.007

**Hypothesis / alert condition:** Every matching successful rule write; review change context.

**Required telemetry:** The connector must populate `AzureActivity`; confirm completeness and latency. Use [query.kql](query.kql) to inspect results before creating a scheduled analytics rule.

**Triage:** Review operation details in AzureActivity/ARM, NSG before/after, rule exposure, initiator and change ticket.

**Common false positives / benign cases:** Approved network changes, IaC deployments and platform automation.

**Recommended rule settings (lab starting point):** Run every 15 minutes, query previous 60 minutes; design grouping or suppression to avoid duplicate alert storms from overlapping lookback windows.

**What to validate:** Compare to known benign events, approved synthetic positives, sample volumes, ingestion delay, field population and analyst usefulness. Consult [validation plan](../../docs/validation-plan.md).

**Deployment:** Manually build a scheduled analytics rule in Sentinel after testing. `metadata.json` is **not** a deployable Sentinel rule definition. Avoid auto-blocking or auto-disabling identities from these heuristics.
