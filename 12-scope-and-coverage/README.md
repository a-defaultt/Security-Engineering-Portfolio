[Portfolio](../README.md)  /  Case 12 of 13

# Which component can answer which question?

**Scope and coverage · A responsibility map for a layered SOC**

“Is the machine covered?” turned out to be several different questions. Management knew the device existed. A security service could be running locally. An investigator might still lack a usable event for the time in question.

I organized this map around the evidence needed for a decision. The tools in parentheses are examples from my projects. They illustrate roles across projects without describing a single installation.

```mermaid
flowchart TD
    Q["What needs verification?"] --> E["Endpoint activity"]
    Q --> N["Network activity"]
    Q --> D["Delivery and response"]
    E --> E1["Process or file evidence"]
    N --> N1["Flow or protocol record"]
    D --> D1["Receiver record and outcome"]
    E1 --> R["Review coverage for this time window"]
    N1 --> R
    D1 --> R
```

## Responsibility matrix

| Role and example | Evidence it contributes | What still needs checking |
| --- | --- | --- |
| Management · Tactical RMM | Inventory, task history and configuration results | Confirm the task actually changed the device |
| Endpoint protection · Rustinel, Defender | Local detections and protection state | Check event time, action result and subsequent state |
| Network detection · Suricata | Alerts on observed traffic | Attribute the connection to a process if possible |
| Network context · Zeek | Connection and protocol metadata | Establish which host and time interval the record covers |
| SIEM · Wazuh | Indexed records, rule matches and correlation | Determine whether supporting sources were reporting |
| Threat intelligence · OpenCTI | Indicator source, lifecycle and sightings | Establish relevance to the observed activity |
| Advisory tracking · GridRadar | Product and version context for external notices | Check inventory freshness and applicability |
| Orchestration · Shuffle | Workflow state, routing and delivery attempts | Confirm the receiver accepted the work |
| Case management · DFIR-IRIS | Evidence references, owners and decisions | Check the supporting records before closure |
| Forensics · Velociraptor | Scoped collection and returned artifacts | Distinguish an empty collection from a failed one |
| Local AI | Suggested classification and similar cases | An analyst reviews competing explanations |
| Response service | Authorized action and dispatch receipt | Confirm the intended state independently |
| Notifications · chat and email | Delivery of a reference | Verify human acknowledgement separately |
| Health monitoring · Zabbix | Service health and processing progress | Reconcile missed records after an interruption |
| Recovery · GridBackup | Snapshot and restore workflow | Check restored content and application behavior |
| Knowledge base | Reviewed decisions, procedures and lessons | Preserve original evidence under separate access controls |

## A monitoring error I corrected

A remote connectivity check could misclassify an offline client as a failed network exit. I separated the device’s own reachability from the health of the route it was expected to use. Reachable clients passed their self-checks. I leave offline clients outside that claim until they report again.

## How I would use the map on a shift

Suppose a synthetic device appears online, an analyst receives an alert, and a case exists. The investigator requests a collection and receives an empty result. I would first check whether the request completed on the intended device for the relevant time range. If the collection failed, activity remains unknown. If it completed and found nothing, the narrower conclusion is that this specific collection returned no matching records.

The same distinction applies to metrics. For a hypothetical group of ten enrolled devices, eight return health checks and seven deliver fresh events. Reporting seven of eight answers a question about respondents. Reporting seven of ten answers a question about the enrolled population. I would show both and retain the two nonresponders in the follow-up queue.

**Related work** · [Host monitoring](https://github.com/a-defaultt/gridwatch) · [Restore procedure](https://github.com/a-defaultt/GridBackup/blob/main/HOWTO.md) · [Integration trace](../11-component-integration/README.md)

---

[← Previous](../11-component-integration/README.md)  ·  [All cases](../README.md)  ·  [Next →](../13-pre-disclosure-warning/README.md)
