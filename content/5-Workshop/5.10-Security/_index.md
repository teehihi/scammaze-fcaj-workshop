---
title: "Security"
weight: 10
chapter: false
pre: " <b> 5.10. </b> "
---

{{% notice warning %}}
**PLANNED** — This lab describes the intended AWS implementation. Record observed results after deployment.
{{% /notice %}}


| Boundary | Planned control | Validation |
| --- | --- | --- |
| Browser to CloudFront | HTTPS and intended origins with conservative security headers compatible with WebGL and assets. | Check HTTPS, browser errors and blocked unsafe content. |
| CloudFront to S3 | Signed Origin Access Control and Block Public Access. Encryption at rest. | Direct anonymous reads fail and distribution reads succeed. |
| Browser to API | Scope-aware JWT authorization, validation of issuer, expiry and intended audience/client. Exact allowed origins. | Missing, expired and wrong-scope tokens fail. CORS and data isolation are tested separately. |
| Lambda to DynamoDB | Per-function IAM access, owner from verified subject, and conditional writes. Encryption at rest with reviewed policies. | A second account cannot observe or change another user’s data. |
| Operations | Short retention, restricted log access, sanitized fields, no request bodies or secrets. | Inspect redacted test logs and verify IAM boundaries. |

Use test accounts and synthetic checkpoints. Limit payload sizes, throttling and retry rates, and review credentials, callbacks and retention before an external demo.

[EVIDENCE REQUIRED: IAM review, redacted security test log and isolation trace]

See [IAM best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) and [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html).
