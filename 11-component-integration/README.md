[Portfolio](../README.md)  /  Case 11 of 13

# Following one alert across system boundaries

**Component integration · Documented handoffs and a synthetic end-to-end trace**

A workstation observation, a network record, a chat notification and a case note can all refer to one investigation. Counting all four as independent detections makes the evidence look stronger than it is. Collapsing them all into one row loses the original observations.

I use three levels of identity. An event identifies one observation. An alert identifies a detection decision. A case groups work that may involve many alerts. A delivery attempt is a receipt attached to one of those objects.

## How the parts communicate

```mermaid
flowchart TD
    EP["Endpoint sensor"] -->|"Structured events"| SIEM["SIEM"]
    NS["Network sensor"] -->|"Selected logs"| SIEM
    TI["Intelligence platform"] -->|"Indicator export"| SIEM
    SIEM -->|"Sightings"| TI
    SIEM -->|"Signed webhook"| W["Workflow engine"]
    SIEM -->|"Message"| N["Notification"]
    W -->|"Create or append"| C["Investigation case"]
    C -->|"Evidence references"| A["Analyst"]
    N -->|"Alert reference"| A
```

These are logical interfaces from documented work. The diagram omits deployment locations and combines related functions. The identifiers and retry behavior below belong to the lab.

| Interface | Payload and transport | Receiver’s acceptance check |
| --- | --- | --- |
| Endpoint → collector | A local agent reads structured event records | Source, device and observation time remain distinguishable |
| Network → collector | Sensor logs contribute connection metadata | A time match needs supporting asset context |
| Intelligence ↔ detector | Scheduled indicator exports and returned sightings | The loaded revision is identifiable and a sighting links to original evidence |
| SIEM → workflow | A signed webhook sends selected alerts | A duplicate delivery preserves the alert identity |
| Workflow → case system | An API creates a case or appends a note | An analyst can retrieve the receiving record |
| SIEM → notification | A separate message carries a reference | A message does not count as another detection |

## Trace A-17 through a retry

| Step | Synthetic record | Result |
| --- | --- | --- |
| 1 | E-1 from a device and N-9 from the network | Two observations associated with the same fictional asset |
| 2 | A-17 references E-1 and N-9 | One alert with two evidence references |
| 3 | The receiver writes C-04, but the sender misses the acknowledgement | One case, delivery uncertain to the sender |
| 4 | The sender retries A-17 | One case, one alert, two delivery attempts |
| 5 | A-18 on the same asset adds E-2 | A new observation is retained in the open case |
| 6 | The response decision becomes more urgent | The lab opens a separate review so the change is visible |

The [offline lab](../lab/README.md) checks this trace using fictional identifiers. In the documented integration I grouped repeat hits by detection and device within a bounded period. The lab deliberately omits production time windows and uses an explicit change in urgency.

## The return path

```mermaid
flowchart TD
    Case["Case evidence"] -->|"Selected context"| AI["Triage assistant"]
    AI -->|"Suggested verdict"| Analyst["Analyst"]
    Case -->|"Original records"| Analyst
    Analyst -->|"Scoped request"| DFIR["Forensic collection"]
    DFIR -->|"Evidence reference"| Case
    Analyst -->|"Authorized request"| Action["Response service"]
    Action -->|"Receipt"| Check["Outcome review"]
    Agent["Fresh observation"] --> Check
    Check -->|"Verified or open"| Case
    Case -->|"Reviewed lessons"| KB["Knowledge base"]
```

This second diagram shows the review design. The assistant proposes a verdict. The human reviewer owns the decision. A response receipt and a fresh device observation answer different questions. A case write-up can inform future work after review. Automatic publication of all case indicators is outside the demonstrated workflow.

**Failure test.** Remove the notification from the story. Can an analyst still find the event and case? Now remove the case. Can the message establish that an investigation exists? Those two questions motivated the [delivery checks](../01-soc-architecture/README.md).

---

[← Previous](../10-endpoint-hardening/README.md)  ·  [All cases](../README.md)  ·  [Next →](../12-scope-and-coverage/README.md)
