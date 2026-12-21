[Portfolio](../README.md)  /  Case 03 of 13

# What counts as a protected endpoint?

**Endpoint detection and response · Staged deployment with recurring checks**

A deployment task marked “successful” told me the installer had finished. It left three questions open. Could the sensor run, could it produce an event, and could an analyst retrieve that event?

I used a staged rollout for a Windows endpoint sensor. A separate prerequisite check handled a runtime dependency that some machines lacked. Separating the two operations let me fix a missing dependency without reinstalling the sensor on machines that were already healthy.

```mermaid
flowchart TD
    A["Management inventory"] --> B{"Device reachable?"}
    B -->|No| C["Await next check-in"]
    B -->|Yes| D["Verify prerequisites and package"]
    D --> E["Apply or retain installation"]
    E --> F["Read service state"]
    F --> G["Check evidence at collector"]
    C -->|"Reconnect"| D
```

## My acceptance criteria

| Evidence | What I can say | What remains open |
| --- | --- | --- |
| Inventory entry | The device is known | Its current state |
| Verified package and prerequisite | The selected package is ready | Installation and service health |
| Running service | The local agent started | Rule content, connectivity and event delivery |
| Fresh event at the collector | This event traversed the expected path | Coverage of other behaviors and future availability |

I checked both the downloaded archive and its executable against expected digests. Configuration and logs were kept separate from the program files. That made it possible to undo installation while retaining evidence needed for troubleshooting.

The pilot preceded a wider rollout. The recorded deployment checks passed on the pilot and an additional group of workstations. A recurring policy picked up devices that missed the initial window. I kept the machine count out of the portfolio because it describes a past deployment population and gives no reliable current coverage percentage.

## A failure worth preserving

A freshly booted device can appear in management before its event collector connects. I separated transient startup from persistent failure by repeating health checks. An offline device stays pending until it replies. A persistent error on a reachable device is a separate investigation.

**Synthetic acceptance test.** Device B reports an active service but its newest collector event predates the rollout. The deployment check passes, while current telemetry remains unverified. The next useful check is a timestamped benign event from B at the receiving end.

The [coverage matrix](../12-scope-and-coverage/README.md) extends this distinction to network sensors, forensic collection and response.

---

[← Previous](../02-detection-engineering/README.md)  ·  [All cases](../README.md)  ·  [Next →](../04-soar-automation/README.md)
