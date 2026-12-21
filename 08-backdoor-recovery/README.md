[Portfolio](../README.md)  /  Case 08 of 13

# Keeping offline devices in a backdoor response

**Backdoor containment and recovery · Same incident as case 07**

The original sweep covered reachable machines. A quiet result from that sweep could not answer what happened on a laptop that was switched off. I separated the list of exposed devices from the list of completed response actions and tracked each machine through recovery.

I worked on scoping, containment decisions and endpoint follow-up. The response also depended on colleagues who investigated delivery, handled account actions and coordinated business impact. This is the response side of [the investigation](../07-malware-investigation/README.md), counted once.

```mermaid
flowchart TD
    A["Device in scope"] --> B{"Reachable?"}
    B -->|No| C["Pending with owner"]
    C -->|"Check-in"| B
    B -->|Yes| D["Preserve evidence and contain"]
    D --> E["Remediate or rebuild"]
    E --> F["Check device state"]
    D --> G["Review affected identities"]
    F --> H{"Recovery criteria met?"}
    G --> H
    H -->|No| I["Keep follow-up open"]
    H -->|Yes| J["Authorize return to service"]
```

## What each action established

| Stage | Evidence I used | Limit |
| --- | --- | --- |
| Scope | Exposure records, endpoint findings and last contact | A single lead can justify investigation while execution remains uncertain |
| Containment | Action results followed by process, persistence and connection checks | A queued task establishes intent only |
| Recovery | Clean rebuild or remediation record, new enrollment and fresh telemetry | A scan result covers its own point in time |
| Identity review | Session and account follow-up with responsible owners | Rebuilding a machine cannot invalidate remote sessions |

On treated devices, immediate checks found the targeted process, persistence entry, local artifact and associated connections absent. That was useful evidence about the actions just taken. Devices awaiting reconnection or rebuild remained a separate population. I would not infer final fleet-wide recovery from that initial check.

## What I changed in my triage approach

Some meaningful alerts were infrequent. A queue sorted primarily by volume made routine noise more prominent. I prioritized a separate review of rare, high-impact detections and treated the absence of historical sensor data as a limit on the timeline.

**Synthetic handoff.** Alder is offline when containment starts. The owner records a pending action. When Alder reconnects, a receipt moves it to “dispatched.” A fresh state check and identity review are still needed before the owner can approve release.

The [offline lab](../lab/README.md) models that distinction with fictional receipts. It sends no commands.

---

[← Previous](../07-malware-investigation/README.md)  ·  [All cases](../README.md)  ·  [Next →](../09-storefront-detection/README.md)
