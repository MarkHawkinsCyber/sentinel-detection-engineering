# 🛡️ Microsoft Sentinel | Detection Engineering Lab

![Platform](https://img.shields.io/badge/Platform-Microsoft%20Sentinel-51318F)
![Language](https://img.shields.io/badge/Language-KQL-2878A9)
![Status](https://img.shields.io/badge/Status-Validation%20required-8A5A00)

**Five example scheduled analytics detections** with KQL, machine-readable
lab metadata, triage hints and testing guidance. The goal is to demonstrate
**detection engineering discipline**, not simply collect alert queries.

Prepared by **Mark Hawkins** as an independent defensive-security portfolio resource.

> **Status:** Example detections based on Microsoft reference schemas. No live
> tenant execution, tuning or production deployment has been performed. JSON
> manifests are **portfolio metadata**, NOT native Sentinel rule deployment
> JSON/ARM templates. Build each rule in the Microsoft Sentinel analytics UI
> after tenant-specific validation and approval.

## Detection catalogue

| Rule | Data | Intent |
|---|---|---|
| [Entra password-spray candidate](analytics/entra-password-spray/README.md) | SigninLogs | Multiple accounts targeted from one IP |
| [Windows network-logon failures](analytics/windows-logon-failures/README.md) | SecurityEvent | Repeated 4625 events from an IP to a host |
| [Entra privileged role changes](analytics/entra-role-addition/README.md) | AuditLogs | Review additions to directory roles |
| [Azure NSG rule modification](analytics/azure-nsg-rule-change/README.md) | AzureActivity | Review network security group rule writes |
| [Sign-in success following repeated failures](analytics/signin-success-after-failures/README.md) | SigninLogs | Potential credential guessing followed by access |

## Recommended implementation path

1. Ensure the relevant **connector is enabled** and target tables populate.
2. Run `query.kql` in **Microsoft Sentinel → Logs**. Confirm columns, semantics,
   cost, ingestion lag and whether the query produces expected results.
3. Open each detection's `README.md` for triage guidance and false positives.
4. Build a **scheduled analytics** rule in Sentinel's Analytics UI, using
   `metadata.json` values as **starting suggestions**, not production defaults.
5. Map account/IP/host entities only when fields actually appear in the result.
6. Test on **synthetic or approved test activity**, tune thresholds and grouping,
   and ensure response assignments exist before enabling incidents.

`python3 scripts/validate_repo.py` validates file structure and metadata
references; it is **not** a KQL query parser, rule importer or live test.

## Detection lifecycle

Read the [detection lifecycle](docs/detection-lifecycle.md) and
[validation plan](docs/validation-plan.md). The documented workflow includes:
coverage → hypothesis → data requirements → query → lab validation → precision
and recall review → triage → deployment → review / retirement.

## References

- [Microsoft Sentinel scheduled analytics rules](https://learn.microsoft.com/en-us/azure/sentinel/create-analytics-rules)
- [Entity mapping](https://learn.microsoft.com/en-us/azure/sentinel/map-data-fields-to-entities)
- [SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)
- [AuditLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/auditlogs)
- [AzureActivity](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azureactivity)
- [SecurityEvent](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/securityevent)
