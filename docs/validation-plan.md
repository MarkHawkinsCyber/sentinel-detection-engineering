# Manual validation plan (required)

**No live Sentinel tenant was used to validate these examples.**

For each detection:

1. Validate table availability via `TableName | take 5` (with approved access).
2. Verify relevant fields appear; inspect real event shapes. Confirm ingestion
   delays and the retained time range.
3. Run `query.kql` on a narrow timespan; review performance and cardinality.
4. Observe known benign activity. Create only authorised and harmless synthetic
   positive cases in a test environment; avoid live account lockouts.
5. Record detection results, expected result and misses. Refine thresholds.
6. Configure entity mapping, event grouping and alert suppression explicitly.
7. Keep rules in a review or monitor-only state before enabling incident
   creation or automation. Never auto-remediate on this content alone.
8. Reassess after new data connectors, identity changes or platform updates.

## Caveats

- Scheduled rules with a lookback longer than frequency have overlapping
  windows; duplicate suppression must be planned.
- `SecurityEvent` is not the same as `WindowsEvent`; adapt if your connector
  uses the latter.
- `SigninLogs` here covers interactive user sign-ins; non-interactive and
  service principal sign-ins are in other tables. Detection coverage is partial.
- ATT&CK labels document hypotheses; they do not establish an intrusion.
