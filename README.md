# ![Security Engineering Portfolio by Ahmed Slaimia](assets/oscilloscope.svg)

I build systems that help analysts decide which alerts deserve attention and verify what happened after someone acted. These 13 case studies cover decisions I made, failures I investigated and the evidence I used to judge the outcome.

**[Explore the architecture](ARCHITECTURE.md)** · [Component responsibilities](12-scope-and-coverage/README.md) · [Run the lab](lab/README.md)

[![Seven security operations workflows from event collection to investigation, verification and recovery.](assets/security-architecture.svg)](ARCHITECTURE.md)

**Start with a case** · [A response reached zero agents](04-soar-automation/README.md) · [Two models cleared the same share of noise](06-local-ai-triage/README.md) · [A domain auction looked like a shop](09-storefront-detection/README.md)

## Architecture and engineering

| Case | Decision | Evidence |
| --- | --- | --- |
| [01 · SOC architecture](01-soc-architecture/README.md) | Can an analyst tell a quiet queue from a stalled one? | Delivery checks and a recovery boundary |
| [02 · Detection engineering](02-detection-engineering/README.md) | When is administrative activity sufficiently explained? | Regression results and negative controls |
| [03 · Endpoint detection and response](03-endpoint-detection/README.md) | What counts as a working sensor? | Rollout checkpoints and a stale-event example |
| [04 · SOAR automation](04-soar-automation/README.md) | What does an API acknowledgement prove? | A public regression test and a persistence failure |
| [05 · Threat intelligence](05-threat-intelligence/README.md) | How do indicators survive retries and retirement? | Publisher and consumer code, tests and a feedback loop |
| [06 · Local AI triage](06-local-ai-triage/README.md) | How much does retrieval help, and which errors matter? | Five complete configurations across 155 cases |

## Investigation and prevention

| Case | Decision | Evidence |
| --- | --- | --- |
| [07 · Malware investigation](07-malware-investigation/README.md) | How do you distinguish delivery, execution and exposure? | A reconstructed evidence ledger |
| [08 · Backdoor recovery](08-backdoor-recovery/README.md) | What happens when a machine is offline during containment? | A recovery decision and separate identity review |
| [09 · Fake storefront detection](09-storefront-detection/README.md) | When do shared brand assets justify escalation? | A false positive and a rejected discovery method |
| [10 · Endpoint hardening](10-endpoint-hardening/README.md) | When should a change stop for review? | Report-only checks, safe refusal and readback |

## Connecting the work

| Case | Decision | Evidence |
| --- | --- | --- |
| [11 · Component integration](11-component-integration/README.md) | How does a single alert cross multiple services? | Two diagrams and a trace through a retry |
| [12 · Scope and coverage](12-scope-and-coverage/README.md) | Which component can answer each question? | A responsibility matrix and coverage example |
| [13 · Early warning before full disclosure](13-pre-disclosure-warning/README.md) | What can a defender do before a CVE or affected range is known? | Advisory replays and a hypothetical escalation |

## Try the offline lab

[![Offline lab](https://github.com/a-defaultt/Security-Engineering-Portfolio/actions/workflows/offline-lab.yml/badge.svg?branch=main)](https://github.com/a-defaultt/Security-Engineering-Portfolio/actions/workflows/offline-lab.yml)

The [lab](lab/README.md) uses fictional records and Python’s standard library. A webhook retry produces one alert. A response receipt leaves the outcome open until a fresh observation arrives. Two classifiers achieve the same accuracy but miss different numbers of escalations.

```sh
python3 lab/trace_lab.py
python3 -m unittest discover -s lab -v
```

## Reading the evidence

The diagrams are simplified reference designs. Tool names describe experience across projects. A line in a diagram does not identify a production network path. Historical test results and benchmark figures come from recorded work. The offline examples are new illustrations and do not rerun the original infrastructure.

Cases 07 and 08 cover two phases of one incident. Case 13 separates advisory monitoring from a hypothetical investigation. Where automation stopped at a dry run or a suggestion, the case states that limit. Live infrastructure details, original case records and private source references are excluded.

[GitHub profile](https://github.com/a-defaultt) · [GridPulse](https://github.com/a-defaultt/GridPulse) · [Sentinel](https://github.com/a-defaultt/Sentinel) · [gridwatch](https://github.com/a-defaultt/gridwatch) · [GridBackup](https://github.com/a-defaultt/GridBackup)
