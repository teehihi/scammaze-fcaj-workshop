---
title: "Results and evidence"
weight: 15
chapter: false
pre: " <b> 5.15. </b> "
---

## Verified on December 19, 2026

[Playable Vercel demo](https://scammaze-fcaj-demo.vercel.app/) · [Cloud Save source on main](https://github.com/teehihi/scam-maze-v2/commit/3bd4879712bc7d0f86395974395b825cced296ee) · [Current SAM source](https://github.com/teehihi/scam-maze-v2/blob/22aa9c4704e0f10342625c026e5370388b1cf7f0/infrastructure/fcaj-cloud-save/template.json) · [Cloud controls layout change](https://github.com/teehihi/scam-maze-v2/commit/b7c10c68d09c52e6d7050543567eb15ce32e6cf9) · [Redacted CLI evidence](https://teehihi.github.io/scammaze-fcaj-workshop/evidence/scammaze-cloud-save-cli.txt).

| Item | Result |
| --- | --- |
| Resources | The Singapore scammaze-fcaj-cloud-save stack completed; Cognito code grant/custom scope, three scoped JWT API routes, an active DynamoDB table and a seven-day CloudWatch log group were checked. See the separate CLI record, not a console screenshot. |
| Authentication boundary | GET /v1/save without an access token returned **401**. |
| Public demo registration | The sign-in page and **Sign up** form were reachable. Cognito is configured to verify email; code delivery was not tested. |
| Live AWS with the local game | In the local preview, a test user authenticated, backed up and used Cloud continue with the live API. Alex resumed in the room with the thesis objective. This is not proof of a second device or an end-to-end restore on the new public hostname. |
| Code checks | Six mocked API tests, TypeScript and SAM lint passed. Mock A/B isolation and the 409 concurrency case are not presented as live browser evidence. |
| Boundaries | The **b7c10c6** production deployment was verified Ready on the demo domain, with the Cloud Save launcher in the bottom-right. AWS handles Cloud Save. No S3/CloudFront game hosting, multi-region restoration, or measured cost claim. |

## Evidence not yet collected

The AWS Console screenshots and a full public-host walkthrough are still missing: A backs up, resumes the same checkpoint on a second device or fresh profile, and B has no access to A’s slot. The team’s draw.io diagram is a separate submission; Blog 3’s Product Catalog diagram is not the SCAMMAZE architecture.

[Back to validation](../5.12-testing/) · [Monitoring and budget](../5.11-monitoring-and-cost/).
