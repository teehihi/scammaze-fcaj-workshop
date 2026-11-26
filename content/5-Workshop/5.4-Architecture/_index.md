---
title: "Architecture Design"
weight: 4
chapter: false
pre: " <b> 5.4. </b> "
---

## IMPLEMENTED — browser architecture

The landing portal and game build independently. The game loads a scene, handles a decision in the narrative reducer, updates the UI, and stores a checkpoint through the local adapter. See the [project architecture notes](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/architecture/OVERVIEW.md). The workshop’s AWS hosting option needs source-project review before adoption.

## PLANNED — AWS flows

| Flow | Sequence and boundary |
| --- | --- |
| Content delivery | Browser requests HTTPS assets from CloudFront. An origin miss leads to a signed read against the private S3 REST origin. |
| Authentication | Browser starts Cognito hosted sign-in with authorization code and PKCE. It exchanges the code and supplies an access token to the HTTP API. |
| Checkpoint sync | API Gateway checks token and scope, then Lambda validates the request and scopes the DynamoDB key to the token subject. DynamoDB returns the save or applies a conditional revision update. |
| Learning milestones | An optional authenticated batch sends approved events with stable IDs for deduplication. Gameplay stays local. |
| Operations | AWS SAM defines the environment. IAM restricts deployment and runtime actions. CloudWatch collects operational signals and AWS Budgets sends billing alerts. |

## Owner-authored architecture

[EVIDENCE REQUIRED: Owner-created draw.io source and diagram export]

Use official AWS icons and show account/Region, browser trust boundary, private storage access, access-token flow and separate telemetry paths. After deployment, reconcile the final diagram with the actual stack and explain each connection. See [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/) and [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html).
