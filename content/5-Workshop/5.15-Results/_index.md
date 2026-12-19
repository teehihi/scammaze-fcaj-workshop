---
title: "Results and evidence"
weight: 15
chapter: false
pre: " <b> 5.15. </b> "
---

## Verified on December 19, 2026

[Playable Vercel demo](https://scammaze-fcaj-demo.vercel.app/) · [Cloud Save source on main](https://github.com/teehihi/scam-maze-v2/commit/3bd4879712bc7d0f86395974395b825cced296ee) · [Cloud controls layout change](https://github.com/teehihi/scam-maze-v2/commit/b7c10c68d09c52e6d7050543567eb15ce32e6cf9) · [Redacted CLI evidence](https://teehihi.github.io/scammaze-fcaj-workshop/evidence/scammaze-cloud-save-cli.txt).

| Item | Result |
| --- | --- |
| Resources | The Singapore scammaze-fcaj-cloud-save stack completed; Cognito code grant/custom scope, three scoped JWT API routes, an active DynamoDB table and a seven-day CloudWatch log group were checked. See the separate CLI record, not a console screenshot. |
| Authentication boundary | GET /v1/save without an access token returned **401**. |
| Live AWS with the local game | In a localhost:5175 preview, a test user authenticated, backed up and used Cloud continue with the live API. Alex resumed in the room with the thesis objective. This is not proof of a second device or an end-to-end restore on the new public hostname. |
| Code checks | Six mocked API tests, TypeScript and SAM lint passed. Mock A/B isolation and the 409 concurrency case are not presented as live browser evidence. |
| Boundaries | Vercel serves the Ready production deployment of **b7c10c6** at the demo domain, with the Cloud Save launcher in the bottom-right. AWS handles Cloud Save. No S3/CloudFront game hosting, multi-region restoration, or measured cost claim. |

## Evidence still to collect

- Real, redacted Console screenshots 01–14 at the listed steps; the CLI transcript is separate evidence.
- Backup from A1, resumed checkpoint from a clean profile/second device A2, and account B unable to see A's slot on the stable deployment. Do not capture usernames, tokens or save data. Optional delete/cleanup screenshots only after authorization.
- A separate team-authored draw.io XML file. The published Product Catalog blog diagram is a different exercise, not the architecture evidence for SCAMMAZE.

[Back to validation](../5.12-testing/) · [Monitoring and budget](../5.11-monitoring-and-cost/).
