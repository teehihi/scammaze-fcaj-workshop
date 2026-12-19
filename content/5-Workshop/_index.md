---
title: "Workshop: Cloud Save in SCAMMAZE"
weight: 5
chapter: false
pre: " <b> 5. </b> "
menuTitle: "Workshop"
---

## Goal

Deploy and validate checkpoint backup across browser profiles for SCAMMAZE. Vercel serves the existing game. Cognito verifies identity; API Gateway checks the token; Lambda validates the checkpoint and DynamoDB stores one slot per identity. Guest saves stay local. This lab does **not** implement CloudFront asset hosting, or analytics.

- **Use the team's deployment:** [Open the demo](https://scammaze-fcaj-demo.vercel.app/) → [Prepare an account](./5.9-dynamodb-cognito/) → [Run the acceptance tests](./5.12-testing/). Do not recreate the team's stack.
- **Reproduce in your own sandbox:** follow the order below and keep the same checkout and terminal after setting the environment variables.

| Order | Exit check |
| --- | --- |
| [5.2. Prepare](./5.2-prerequiste/) → [5.3. Get the pinned source](./5.3-understanding-scammaze/) | Approved sandbox, intended region and exact source. |
| [5.5. Publish the guest build](./5.5-local-development/) | A stable HTTPS Production URL without AWS attached. |
| [5.6. Deploy SAM](./5.6-aws-preparation/) | Stack finishes with five outputs. |
| [5.7. Connect the frontend](./5.7-s3-cloudfront/) | Three variables and a new Ready build exposing Sign in. |
| [5.8. Validate the API](./5.8-api-gateway-lambda/) → [5.9. Prepare test users](./5.9-dynamodb-cognito/) | Verify 204/401, JWT scope, and two test identities. |
| [5.12. Acceptance](./5.12-testing/) | A1 backs up, A2 resumes, and B cannot see A’s slot. |

[Architecture](./5.4-architecture/) · [Monitoring and costs](./5.11-monitoring-and-cost/) · [Troubleshooting](./5.13-troubleshooting/) · [Cleanup](./5.14-cleanup/) · [Results](./5.15-results/).

{{< section-links >}}
