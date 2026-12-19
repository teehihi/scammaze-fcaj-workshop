---
title: "Project proposal"
weight: 2
chapter: false
pre: " <b> 2. </b> "
---

## 2.1 Introduction

SCAMMAZE V2 uses a 3D first-person setting to help players practice recognizing suspicious claims in ordinary situations. The FCAJ project addresses a focused product problem: **make a checkpoint portable across browsers or devices without requiring guest players to create accounts**.

## 2.2 Problem statement

The original V2 checkpoint is tied to localStorage for one browser origin. Changing profiles or devices loses access to that local copy. A cloud extension must preserve existing replay rules, isolate player accounts, and avoid accidental overwrites when two clients act on the same slot.

## 2.3 Target audience

Students and other players practicing scam awareness, including guided sessions that may continue on another device. Cloud sign-in is optional for players who need portability.

## 2.4 Objectives

Deploy from a pinned game build and SAM template; keep guest Continue working; restore a compatible V3 state; verify per-account isolation and revision safety; and distinguish deployment observations, modeled costs and future evidence.

## 2.5 Proposed solution

The Vercel web game reads its existing local checkpoint. A signed-in player explicitly selects Back up, reads the prior revision and uploads V3. On a browser without a valid local checkpoint, the main Continue action can resume the signed-in account's valid cloud checkpoint. The explicit Cloud continue action remains available. Both pass the checkpoint to the existing replay pipeline. The verified acceptance path is manual; optional autosave in the current source is not a prerequisite.

## 2.6 Current product architecture

The pnpm workspace contains Vite game code under **apps/game**, a separate landing application, and shared TypeScript types. Chapter 1 begins in Alex's room. The browser reducer drives progression and can replay an accepted action log; Lambda validates backup data but does not run the 3D scene. The reproducible workshop source is **2e7c2fb**.

## 2.7 Deployed service responsibilities

| Component | Role |
| --- | --- |
| Vercel | Hosts the HTTPS V2 game, not the source of save data. |
| Cognito Lite | Issues access tokens and supports email-verified signup on the dedicated demo. Fresh sandbox stacks default to admin-created users. |
| API Gateway HTTP API | Three routes on /v1/save, scoped JWT validation, precise CORS, throttling. |
| Lambda Node.js 22 | Validates V3, uses token sub as identity, conditional revision writes/deletes. |
| DynamoDB on-demand | One slot per verified sub; strongly consistent reads and conditional writes. |
| IAM and CloudWatch Logs | Narrow table/log permissions; seven days of log retention. |
| SAM and CloudFormation | Reproducible stack in Singapore; S3 only stages the Lambda artifact. |

Browser → Cognito → API Gateway → Lambda → DynamoDB is the implemented save flow. CloudFront asset delivery, analytics, AI endpoints and multi-region replication are out of scope. [Architecture walkthrough](../5-workshop/5.4-architecture/).

## 2.8 Security and risks

Use Cognito code grant with PKCE and a required access-token scope on all routes. The Lambda chooses a slot from JWT sub rather than any player ID supplied in the request. It rejects incompatible or oversized saves (50 KiB maximum), and DynamoDB checks the expected revision before change. Use dummy thesis text and do not log checkpoint data. A cloud outage does not disable guest/local play.

## 2.9 Cost estimate

The [Singapore cost calculation](../5-workshop/5.11-monitoring-and-cost/) models 20 test users, 1,500 application calls and up to 3,000 HTTP calls with CORS preflights. Modeled cost is approximately **USD 0.0218/month**, before other free tiers and credits and conditional on included Cognito Lite MAUs. This excludes Vercel, taxes, egress beyond the applicable account-wide allowance, optional alarms and out-of-scope services. It is not an invoice or measured spend. AWS Budgets is optional billing alerting, not a spending cap.

The [saved AWS Pricing Calculator estimate](https://calculator.aws/#/estimate?id=0e0587cd334e3c2d6497d2ff1ce88f8f9cb22791) displays USD 0.02/month for the five priced items; see the Workshop for scope and rounding.

## 2.10 Delivery timeline

| Date (ICT) | Work and status |
| --- | --- |
| 18 Dec 2026 | Reviewed the existing V2 checkpoint and agreed the lab scope: add optional Cloud Save without changing guest play. |
| 19 Dec 2026 | Deployed the Singapore stack and the public game. Verified JWT rejection, CORS and log retention, and restored the demo checkpoint in a separate browser using **Cloud continue**. |
| 20 Dec 2026, before the deadline | Complete the team’s draw.io diagram, capture the actual AWS Console configuration, logs and metrics, and attach the materials before submission. |
| After assessment | Review whether to retain the demo. Clean up temporary resources when no longer needed and only with the account owner’s approval. |

See [results and outstanding checks](../5-workshop/5.15-results/) for the distinction between live observations and tests still planned.

## 2.11 Expected outcomes

A learner can reproduce deployment, explain the scope of each AWS service, verify account separation, and resume a checkpoint using another browser. The work distinguishes observed outcomes, mocked tests, and estimated costs.

## 2.12 References

[Playable V2](https://scammaze-fcaj-demo.vercel.app/) · [Pinned source](https://github.com/teehihi/scam-maze-v2/tree/2e7c2fb31b91504298e6a9995f9a1eec53588d45) · [Workshop](../5-workshop/) · [Cognito authorization endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) · [HTTP API JWT](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) · [DynamoDB condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html) · [AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html).
