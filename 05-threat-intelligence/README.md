[Portfolio](../README.md)  /  Case 05 of 13

# Getting threat intelligence to the detector

**Threat intelligence · Public feed integration and a separate operational feedback loop**

A low-priority event can become important when its address or file hash matches a current indicator. I wanted analysts to see that connection even when a routine reporting filter would otherwise leave the event out.

I built GridPulse to collect and consolidate indicators and Sentinel to consume them. The two public repositories share a feed. A separate operational integration used OpenCTI to distribute intelligence and receive sightings. These are two examples of the same design problem.

## The public implementation

```mermaid
flowchart TD
    Sources["Feed records"] --> GP["GridPulse"]
    GP --> Merge["Merge pending and current indicators"]
    Merge --> Write{"Publish succeeded?"}
    Write -->|No| Pending["Retain pending batch"]
    Pending -->|"Retry"| Merge
    Write -->|Yes| Feed["Shared indicator feed"]
    Feed --> Cache["Sentinel read-only cache"]
    Events["Event records"] --> Match["Compare address or hash"]
    Cache --> Match
    Match --> Review["Prioritize matched evidence"]
```

I used a shared feed so publication could run independently of investigation. The cost is a period in which publisher and consumer can disagree. The publisher keeps failed work for the next run and deduplicates by indicator type and value. The consumer can use local data, so freshness matters.

| Boundary | Failure to consider | Evidence to inspect |
| --- | --- | --- |
| Publisher → feed | A failed write or repeated batch | Pending batch, then a successful merged write |
| Feed → detector | Last successful sync is old | Consumer refresh time and actual loaded data |
| Detector → analyst | A shared service matches an indicator | Source, timestamp and associated activity |

## The lifecycle continues after publication

In the operational design, detectors consumed selected indicators and the SIEM sent sightings back to the intelligence platform. Publication of a reviewed case was demonstrated manually. Automatic publication on every case closure remained a proposal in the reviewed record.

A device returning after time offline can still match a retired indicator. I worked on a rule that lowers the priority of a retired match while preserving the original evidence. The release notes record separate active and retired rule checks. Those checks alone cannot establish whether the feed refresh reached every consumer.

For an end-to-end acceptance test, I would take a fictional indicator through publication and retirement, reconnect a lab consumer, and compare the loaded state with the next alert. That final transition remains a verification step.

**Synthetic trace.** Indicator I-7 enters a failed batch, appears again on retry and reaches the feed once. A later event matches I-7. The analyst checks whether the indicator was current when observed before treating it as evidence of compromise.

**Code to inspect** · [Publisher](https://github.com/a-defaultt/GridPulse/blob/master/src/delivery/google_sheets_sync.py) · [Retry tests](https://github.com/a-defaultt/GridPulse/blob/master/tests/test_google_sheets_sync.py) · [Consumer](https://github.com/a-defaultt/Sentinel/blob/main/core/google_sheets_client.py) · [Match tests](https://github.com/a-defaultt/Sentinel/blob/main/tests/test_google_sheets_iocs.py)

---

[← Previous](../04-soar-automation/README.md)  ·  [All cases](../README.md)  ·  [Next →](../06-local-ai-triage/README.md)
