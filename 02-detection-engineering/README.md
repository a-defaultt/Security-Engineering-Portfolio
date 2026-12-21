[Portfolio](../README.md)  /  Case 02 of 13

# Tuning a noisy rule without hiding the next incident

**Detection engineering · Deployed attribution and separately documented replay tests**

A security alert attributed a script to an endpoint management tool. The easy way to clear the queue would have been to trust the tool’s name. That would also reduce attention on an event whose command line merely mentioned that tool.

I worked on two checks. First, identify the actual process or its parent from structured fields. Second, corroborate that attribution against a read-only record of work on the same endpoint. The alert card identifies the administrative job when the records agree. I designed the routing so routine matches can go to a digest while sensitive activity still reaches an analyst promptly. Later checks tightened attribution further. I treat the additional hardening as a code change until the deployed revision is confirmed.

```mermaid
flowchart TD
    Event["Process event"] --> Fields{"Structured origin available?"}
    Fields -->|No| Keep["Keep original alert"]
    Fields -->|Yes| History["Check management history"]
    History --> Match{"Same asset and relevant run?"}
    Match -->|No| Keep
    Match -->|Yes| Context["Attach verified context"]
    Context --> Review["Evaluate rule and severity"]
```

## The tests I care about

A successful match is only half the test. I also want the nearest plausible wrong match to fail.

| Synthetic input | Expected treatment | Why |
| --- | --- | --- |
| A documented task on device A matches an observed process on A | Attach the task context | Two independent records agree |
| The same task ran on device B | Keep the original priority | One device cannot explain another |
| Only the command text mentions the management tool | Preserve the alert | Text alone cannot establish origin |
| The history service is unavailable | Leave attribution unresolved | Missing evidence cannot justify a downgrade |

The managed-task check follows a different decision path from an indicator match. I kept those evaluations separate so that verified administrative activity could explain one observation without clearing unrelated risk.

## Release evidence

| Historical checkpoint | Recorded result | What it established |
| --- | --- | --- |
| Initial noise reduction | 386 log tests passed | The existing fixtures still produced their expected classifications |
| Targeted filter build | 185 checks and 7 subtests passed | The sandbox could not start the rule replay suite. It ran 0 of 645 cases. |
| Separate operational record | 645 of 645 replay cases reported as passing | The operations log records a separate run. The local build report cannot verify it independently. |
| Management provenance check | Matching device attributed, other device unmatched, unrelated event unchanged | The attribution check distinguished those three trials |

These are distinct records with overlapping coverage. I keep the environment and scope beside each result. A blocked run is neither a pass nor a failure of the rules themselves. I also avoided turning a forecast of fewer notifications into a measured result. To estimate the operational benefit, I would compare reviewed alerts per shift and manually sample the downgraded population.

**Related code.** [Sentinel’s enrichment tests](https://github.com/a-defaultt/Sentinel/blob/main/tests/test_google_sheets_iocs.py#L60-L91) show a similar testing pattern for a positive indicator match and an unchanged control event. They are separate from the historical log suites.

---

[← Previous](../01-soc-architecture/README.md)  ·  [All cases](../README.md)  ·  [Next →](../03-endpoint-detection/README.md)
