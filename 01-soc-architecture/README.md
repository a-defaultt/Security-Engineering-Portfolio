[Portfolio](../README.md)  /  Case 01 of 13

# How I check that an alert reached an analyst

**SOC architecture · Implemented monitoring and case routing**

A security dashboard can look healthy while new cases have stopped arriving. I saw this when a workflow queue stalled. The detection service still had events, but an analyst looking only at the case queue could have mistaken the silence for a quiet shift.

I separated three questions. Did the sensor send an event? Did a rule raise an alert? Did the investigation system accept it? Each one needs evidence from a different place.

## Where the evidence comes from

```mermaid
flowchart TD
    E["Endpoint events"] -->|"Agent logs"| S["Event correlation"]
    N["Network observations"] -->|"Selected records"| S
    S -->|"Selected alerts"| W["Workflow queue"]
    S -->|"Notification"| A["Analyst"]
    W -->|"Case or case note"| C["Case record"]
    C -->|"Evidence and history"| A
    W -->|"Queue age and progress"| H["Service health"]
    H -->|"Delivery warning"| A
```

I worked on the handoff from Wazuh through Shuffle to DFIR-IRIS. A notification can arrive independently of a case. Counting both outputs as independent observations would inflate the evidence count. Treating one as proof of the other would hide delivery failures.

| Component | Responsibility | Evidence needed for the next step |
| --- | --- | --- |
| Sensor | Observe activity within its field of view | A timestamped event associated with the right asset |
| Correlation service | Apply detection rules | A retrievable alert with a source reference |
| Workflow | Route eligible alerts | An intake result and a receiving case reference |
| Case system | Preserve the investigation | A case or note the analyst can retrieve |
| Health monitor | Detect stalled processing | Queue age, intake freshness and last successful processing cycle |

## What changed after the stall

I added outcome checks alongside service checks. A process can be alive while work accumulates. Queue depth indicates volume, oldest item age indicates delay, and a fresh processing timestamp tells me whether work is moving. I also used an external availability check to distinguish a local reporting problem from a wider outage.

The recovery record includes a successful intake heartbeat and subsequent processing cycles. That supports a narrower conclusion than “every missed alert arrived.” A backlog reconciliation still needs source-to-case counts and an explanation for unmatched records.

**Synthetic trace.** For alert A-17, a message arrives but no case can be found. I would keep the original alert, mark delivery incomplete and check the last confirmed handoff before replaying anything. The [integration walkthrough](../11-component-integration/README.md) shows how a retry can avoid creating a duplicate.

**Related work.** [gridwatch](https://github.com/a-defaultt/gridwatch) illustrates the host monitoring layer. Its resource graphs answer a different question from an end-to-end delivery check.

---

[All cases](../README.md)  ·  [Next →](../02-detection-engineering/README.md)
