[Portfolio](../README.md)  /  Case 06 of 13

# What a 97% simulated closure rate can hide

**Local AI for SOC triage · Offline benchmark and a suggestion-only pilot**

Two configurations would have cleared 97% of routine cases in an offline evaluation. One missed two required escalations. The other missed none in the sample. That difference mattered more to my deployment decision than a few seconds of latency.

I evaluated a local model because the input included sensitive investigation context and the available hardware was CPU-only. Retrieving similar analyst decisions let me test the value of examples without training a new model. The trade-off is that past decisions can carry bias into the next investigation.

```mermaid
flowchart TD
    A["Labeled evaluation case"] --> B["Prepare evidence"]
    B --> C["No examples"]
    B --> D["Retrieve similar cases"]
    B --> E["Exclude same-family examples"]
    C --> F["Model verdict"]
    D --> F
    E --> F
    F --> G["Compare with reference label"]
    G --> H["Review every missed escalation"]
```

## Benchmark design

The evaluation set contained **155 cases**. There were 109 false positives, 8 benign administrative events, 6 contained true positives and 32 cases requiring escalation. Of the escalation cases, 12 were historical and 20 were synthetic. I counted a missed escalation whenever a case requiring escalation received a different verdict. Closing a true threat as routine is a separate, narrower error.

### Recorded results from complete runs

| Configuration | Missed escalations | Routine cases marked for closure | Four-class accuracy | Median latency |
| --- | ---: | ---: | ---: | ---: |
| Qwen4 with similar cases, low reasoning | 0 / 32 | 97% | 97% | 75 s |
| Qwen4 with other families only, low reasoning | 0 / 32 | 80% | 83% | 87 s |
| Qwen4 without examples, low reasoning | 0 / 32 | 65% | 69% | 77 s |
| GPT-OSS 20B with similar cases, low reasoning | 2 / 32 | 97% | 92% | 72 s |
| GPT-OSS 20B with similar cases, medium reasoning | 2 / 32 | 96% | 94% | 101 s |

The closure column is a simulation on the 117 routine cases. These figures come from the recorded evaluation. I excluded a higher-reasoning run that stopped after 139 cases to keep denominators comparable.

## Why I kept the pilot advisory

Removing same-family examples reduced Qwen4 accuracy from 97% to 83%. The benchmark also had a small escalation sample, synthetic examples from one template and a risk of retrieving decisions made after the test case. A closed-case index naturally overrepresents issues that were easy to close.

I kept analysts responsible for disposition. The overnight pilot adds one suggestion to an open case, including examples that support the proposed verdict. It leaves the case status unchanged. Automatic closure remains a proposal.

A separate investigation assistant can gather context through read-only tools. I narrowed the allowed actions and checked that requests outside that scope were refused. The assistant can recommend follow-up, while an authorized person decides whether to act.

For the next evaluation I would freeze the retrieval index at each case date, hold out whole incident families and compare suggestions against later human decisions.

[Run the scoring example](../lab/README.md) to see two equally accurate classifiers produce different escalation errors on fictional data. The example illustrates the metric and does not reproduce the private benchmark.

---

[← Previous](../05-threat-intelligence/README.md)  ·  [All cases](../README.md)  ·  [Next →](../07-malware-investigation/README.md)
