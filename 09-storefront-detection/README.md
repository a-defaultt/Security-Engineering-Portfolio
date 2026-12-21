[Portfolio](../README.md)  /  Case 09 of 13

# When a domain auction looks like a fake shop

**Brand protection · Implemented monitoring, classification and human review**

One of the most useful findings in my fake-storefront project was a false positive. A parked domain displayed its own name and an auction price. The classifier counted the brand text and a low price as evidence of a shop. Both signals came from the same parking page.

I built a review process that separates discovery from classification and keeps a person responsible for reporting. A lead can come from a certificate record, a public advertisement or a customer report. The most useful next question is whether the page actually offers products and who claims to operate it.

```mermaid
flowchart TD
    A["Public signals and reports"] --> B["Group by storefront"]
    B --> C["Review page and business context"]
    C --> D{"What is the page offering?"}
    D -->|"Domain for sale"| E["Record parking page"]
    D -->|"Products"| F["Check seller identity and claims"]
    D -->|"Unclear"| G["Keep under review"]
    F --> H["Human disposition"]
    H --> I["Track outcome and recheck"]
```

## Three fictional review cards

| Observation | How I interpret it | Next decision |
| --- | --- | --- |
| A domain auction shows the name and a bid | The price refers to the domain | Dismiss the storefront finding and retain the context |
| A retailer uses official product photos under its own identity | Shared imagery can be legitimate | Check the relationship before reporting |
| A shop claims to be official but provides conflicting business details | The identity claim needs corroboration | Preserve a review record and escalate privately |

## Timing a report

I added the time of the first support report to the tracker. This lets a reviewer distinguish when a customer-facing team first raised a concern from when automation discovered the site. The distinction matters when checking whether monitoring provided an earlier warning.

## An experiment I decided against

I evaluated whether shared filenames and image fingerprints could find copies that omitted the brand name. Product images were often renamed or hosted elsewhere, while generic template images connected unrelated merchants. I left that discovery method out of the deployed workflow. A high match count would have added work without reliably locating the intended stores.

The project also produced a documented suspension. The registrar response was checked against registry status and site availability. I treated a failed page load alone as insufficient evidence of a takedown. A later recheck matters because availability can change.

**Scope.** The tool organizes evidence and follow-up. Business ownership and the decision to submit a report remain with authorized reviewers. No live domain or customer report is reproduced here.

---

[← Previous](../08-backdoor-recovery/README.md)  ·  [All cases](../README.md)  ·  [Next →](../10-endpoint-hardening/README.md)
