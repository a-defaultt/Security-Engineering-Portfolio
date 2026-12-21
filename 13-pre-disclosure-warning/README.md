[Portfolio](../README.md)  /  Case 13 of 13

# Detecting early warning signs before a vulnerability is fully disclosed

**GridRadar · Implemented advisory correlation and replay tests · Synthetic investigation example**

A vendor can warn that a security update is coming before it publishes affected versions or a CVE. An analyst still needs to decide whether to notify an owner, monitor for updates or take an immediate protective action.

I built GridRadar to relate public reports to a software inventory and preserve the history as information changes. The engineering problem was continuity. A report can start without a stable identifier, later gain a formal advisory and finally change the exposure assessment. I wanted one coherent record without merging unrelated stories about the same product.

```mermaid
flowchart TD
    A["Public notice or pre-announcement"] --> B["Record source and time"]
    B --> C["Compare with inventory"]
    C --> D{"Affected versions known?"}
    D -->|No| E["Watch and request clarification"]
    D -->|Yes| F["Assess applicability"]
    E -->|"New advisory"| F
    F --> G["Update decision and owner"]
    H["Independent internal observation"] --> I["Investigate observed impact"]
    I -->|"Corroborated evidence"| G
```

## What the implementation covers

| Input | Decision | Evidence that changes it |
| --- | --- | --- |
| A credible warning lacks an identifier | Track the report and identify the owner | An advisory, corrected scope or independent confirmation |
| An update adds an identifier | Link it when the reports share supporting evidence | A product name alone is insufficient |
| Version ranges are published | Compare with the inventory | A stale or missing version keeps exposure unresolved |
| A feed stops responding | Record a collection problem | A successful fetch restores confidence in freshness |

The replay suite includes a supply-chain notice without a CVE, an evolving warning that changes priority within one thread, and a version outside the affected range. Historical imports are processed without paging analysts. Those examples test different errors, including missing a relevant warning and repeatedly notifying on the same incident.

A later local revision also considers evidence of exploitation when prioritizing a subset of advisories. I keep that change separate from the remote replay suite because the revision has not been published in the project repository.

## A hypothetical undisclosed vulnerability

Imagine an application restarts unexpectedly and a separate record shows a policy violation. I would establish whether both observations concern the same service instance, review recent changes, and escalate any verified impact privately. A configuration mistake, a known defect and a previously unknown issue remain competing explanations.

If the responsible team confirmed a previously unknown defect, the next steps would be private coordination, remediation and verification. Any public account would follow disclosure clearance. The documented contribution is early warning and triage. An original zero-day discovery would require separate evidence and confirmation.

**Acceptance test.** Replay a fictional pre-announcement followed by a signed vendor advisory and a corrected version range. Expect one tracked issue, a recorded change of assessment and no duplicate notification for an unchanged update. The example illustrates the review process without publishing a target, exploit or unresolved technical detail.

---

[← Previous](../12-scope-and-coverage/README.md)  ·  [All cases](../README.md)  ·  [Run the lab](../lab/README.md)
