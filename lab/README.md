[Portfolio](../README.md) / Offline lab

# Follow a retry, a response and a triage mistake

The [example](trace_lab.py) uses Python 3.9+ and the standard library. It reads no customer data, makes no network requests and changes no endpoint state. The labels and identifiers are invented. It runs a scoring function using fixed predictions. It does not run a language model.

From the repository root, run the demonstration and the [tests](test_trace.py).

```sh
python3 lab/trace_lab.py
python3 -m unittest discover -s lab -v
```

![Offline lab output. The same alert is delivered twice. One score misses a required escalation despite identical overall accuracy.](../assets/lab-output.png)

This capture shows a local run with fictional records. Compare the last two lines. Both sets of predictions get seven answers right, but only one catches both escalations.

## What to look for

| Exercise | Expected result | Why it matters |
| --- | --- | --- |
| Deliver A-17 twice | C-04 contains one alert with two evidence references | A retry adds a delivery attempt |
| Send A-18, then raise urgency with A-19 | C-04 retains two alerts and C-05 opens for review | A change of urgency stays visible |
| Accept a request with zero affected agents | Dispatch remains unverified | Transport success is insufficient |
| Dispatch to one target, then confirm its state | Pending becomes verified only with fresh confirmation | A receipt and an observed outcome are separate |
| Compare the two sets of eight predictions | Both score 7/8, with zero versus one missed escalation | Identical accuracy can hide different risks |

Try changing just the last predicted label in the cautious example to match the reference. Re-run the demonstration and inspect which count changes. The test suite deliberately fixes the original comparison, so restore the example before running the tests again.

## Boundaries

The case book assumes one open review period and in-memory state. The original receipt must be identical on retry. A conflict raises an error for review. There is no durable queue or production policy here. The single-target example assumes the caller has already verified the identity and freshness of the observation.

[Response decisions](../04-soar-automation/README.md) · [Triage evaluation](../06-local-ai-triage/README.md) · [Integration trace](../11-component-integration/README.md)
