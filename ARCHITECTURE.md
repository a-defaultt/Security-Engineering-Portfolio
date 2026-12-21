[Portfolio](README.md) / Architecture

# From observation to verified outcome

If an alert reaches a chat channel but the case queue is empty, which step failed? I separate the event, the alert, the delivery receipt and the investigation record so I can check each one independently.

![Seven workflows covering detection, threat intelligence, case routing, analyst review, response verification, health monitoring and recovery.](assets/security-architecture.svg)

Each row is a separate logical workflow. These examples combine work from several projects. They omit deployment locations, network routes, credentials, schedules and detection thresholds.

## What crosses each boundary

| Workflow | Handoff | What I check |
| --- | --- | --- |
| [Detect](01-soc-architecture/README.md) | Endpoint events and selected network logs from tools such as Suricata and Zeek reach Wazuh. | Can I retrieve the original observation behind the alert? |
| [Enrich](05-threat-intelligence/README.md) | OpenCTI supplies indicators. Detectors can return a sighting when an observation matches. | Can I identify the indicator revision and the evidence for the sighting? |
| [Route](11-component-integration/README.md) | Shuffle receives selected alerts and records the investigation in DFIR-IRIS. Notifications can arrive separately. | Can I find the receiving case? Did a retry preserve the original alert identity? |
| [Review](06-local-ai-triage/README.md) | A local model suggests a verdict. A read-only assistant can collect context. The analyst owns case decisions. | Which evidence supports the suggestion? Does the case still need escalation? |
| [Respond](04-soar-automation/README.md) | An authorized response tool reports a dispatch. A separate observation establishes the outcome. | Did the target state change? Is the evidence fresh? |
| [Monitor](12-scope-and-coverage/README.md) | Health checks track intake, processing progress and service availability independently of alert severity. | Does a quiet queue reflect low activity or a delivery problem? |
| [Recover](https://github.com/a-defaultt/GridBackup/blob/main/HOWTO.md) | A backup job creates a snapshot. A restore drill recovers a test copy and checks its contents. | Do the restored files and database records match the expected data? |

## A concrete example

In the [offline lab](lab/README.md), a fictional alert, `A-17`, references two observations. The receiver writes case `C-04` and the sender retries after losing the acknowledgement. The analyst sees one alert and can still trace both observations. A second exercise compares a response receipt with a fresh check of the target. It takes both to verify the result.

The [integration study](11-component-integration/README.md) shows the two paths in more detail. The [coverage matrix](12-scope-and-coverage/README.md) documents what each component can establish.

## Where automation stops

The broad orchestration workflow was evaluated in dry run. Separate, narrowly scoped controls have recorded live actions. Full automatic isolation and rollback remain unverified. AI suggestions do not change case status. Analysts review evidence before publishing lessons from an investigation.

## A public implementation

[GridPulse](https://github.com/a-defaultt/GridPulse) publishes indicators. [Sentinel](https://github.com/a-defaultt/Sentinel) compares them with Wazuh alerts. These projects illustrate the same detection problem in public code. Their architecture is separate from the OpenCTI example above.

[Back to all 13 case studies](README.md)
