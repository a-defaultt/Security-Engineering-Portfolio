[Portfolio](../README.md)  /  Case 10 of 13

# Hardening the directory used by privileged automation

**Endpoint hardening · Report-only assessment, controlled changes and readback**

A privileged automation job relies on the files it reads. Checking only the identity of the job left a separate question unanswered. Who could modify the directory, its children or the content used by that job?

I worked on a Windows permissions review that started in report-only mode. Existing path checks stayed in place. A separate remediation step corrected ownership and unnecessary write access, then read the effective state back. This kept the assessment usable when an endpoint needed manual review.

```mermaid
flowchart TD
    Start["Read owner and permissions"] --> Safe{"Trusted and fully readable?"}
    Safe -->|No| Stop["Stop and record finding"]
    Safe -->|Yes| Need{"Change required?"}
    Need -->|No| OK["Record verified state"]
    Need -->|Yes| Report["Preview changes"]
    Report --> Approve["Review and authorize"]
    Approve --> Apply["Recheck and apply"]
    Apply --> Verify["Read state again"]
```

## Why I kept three outcomes

| Result | Meaning | Next step |
| --- | --- | --- |
| Compliant | Checked items meet the expected state | Retain a dated record |
| Change required | The scanner can describe a safe correction | Review the change before applying |
| Refused or incomplete | An ownership, link or readability check failed | Investigate the condition separately |

During review, we found that some permission forms were being overlooked, link checks needed to run again immediately before changes, and unreadable items could leave the result incomplete. I tightened those checks and repeated the assessment.

The follow-up dry run recorded a compliant result on every device that responded. The result is bounded to those replies. A separate posture audit also examined endpoint protection settings, which required their own evidence. Folder permissions alone cannot stand in for an endpoint security assessment.

## Rollback and acceptance

I avoided a blanket reset of inherited permissions because that could restore the access the change was intended to remove. For a lab reproduction, I would capture the original security descriptor, test an approved restoration in isolation and verify both the permissions and the legitimate job afterward.

**Synthetic test.** A protected child retains its specific permissions while its parent is corrected. A second run should propose no further change. If one child cannot be read, the result must remain incomplete even when the parent looks correct.

---

[← Previous](../09-storefront-detection/README.md)  ·  [All cases](../README.md)  ·  [Next →](../11-component-integration/README.md)
