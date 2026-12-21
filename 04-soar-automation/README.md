[Portfolio](../README.md)  /  Case 04 of 13

# When a successful API call reaches zero agents

**SOAR automation · Case routing implemented · General containment evaluated in dry run**

I had to decide what a response system should tell an analyst when an API accepts a request but dispatches it to nobody. In my public Sentinel project, I made that condition a failure and added a regression test. A false success could cause an analyst to stop investigating while the affected machine remains unchanged.

```mermaid
flowchart TD
    A["Proposed response"] --> B{"Action authorized?"}
    B -->|No| C["Record proposed action only"]
    B -->|Yes| D["Read dispatch receipt"]
    D --> E{"Dispatch accepted for target?"}
    E -->|No| F["Record failed or partial result"]
    E -->|Yes| G["Await independent evidence"]
    G --> H{"Intended state observed?"}
    H -->|Yes| I["Record verified result"]
    H -->|No| J["Keep outcome open"]
```

The diagram is an acceptance model for one target. The [public implementation](https://github.com/a-defaultt/Sentinel/blob/main/core/response.py) examines affected and failed counts. The [zero-agent test](https://github.com/a-defaultt/Sentinel/blob/main/tests/test_response_soar.py#L107-L110) checks that a simulated success response with no affected agents returns failure. Endpoint verification is a separate responsibility in this design.

## Where automation actually stopped

| Layer | Documented behavior | Boundary |
| --- | --- | --- |
| Workflow intake | Created cases and appended repeat observations | Case creation says nothing about endpoint state |
| General response pilot | Recorded what the decision would have done | A dry run cannot demonstrate containment |
| Scoped automated actions | Recorded real responses to known indicators and server-side blocks | These runs establish only the actions they exercised |
| Isolation and reversal | Designed a separate isolation and recovery path | End-to-end isolation and rollback remain unverified in this account |

I grouped repeat detections into an existing investigation while keeping a change in response urgency visible. The documented change passed 366 workflow tests. The trade-off is that grouping can bury a material change unless the grouping rule explicitly considers the decision required.

## Avoiding repeated responses

One automated response repeated on the same evidence and required a correction. I now separate the decision to open a case from the decision to act on a device. For a regression test, I would replay the same evidence twice and check both the case count and the action count. The offline example below demonstrates the case side of that check.

## The reminder that arrived after the case was handled

A workflow sent an incomplete reminder even though a case existed. I traced the discrepancy to persistence. A small initial record survived while a larger update failed to save. The in-memory copy had hidden the problem until the next read.

The fix changed how the storage layer indexed the large value. A write-and-read test with an oversized example confirmed that the full record could survive the trip. My follow-up check would restart the reader and verify that it reconstructs the same decision without sending a second reminder.

[Run the offline example](../lab/README.md) to compare failed dispatch, pending verification and confirmed outcomes.

---

[← Previous](../03-endpoint-detection/README.md)  ·  [All cases](../README.md)  ·  [Next →](../05-threat-intelligence/README.md)
