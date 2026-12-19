---
title: "Project proposal"
weight: 2
chapter: false
pre: " <b> 2. </b> "
---

## 2.1 Introduction

The team chose SCAMMAZE, a first-person 3D game about recognizing scams, because the game already had checkpoints that let a player resume the story. The project takes on a specific problem: letting players continue on another browser without making accounts mandatory for guests.

## 2.2 Problem statement

The original checkpoint is stored in `localStorage` for one site and browser profile. A player who switches browsers, profiles, or devices cannot read that copy even at the same game URL. Cloud saves must preserve the existing restore flow, isolate accounts, and prevent stale writes when two sessions update the same save.

## 2.3 Target audience

Students and other players practicing scam awareness, including guided sessions that may continue on another device. Cloud sign-in is optional for players who need portability.

## 2.4 Objectives

Deploy from a pinned game build and SAM template; keep guest Continue working; restore a compatible V3 state; verify per-account isolation and revision safety; and distinguish deployment observations, modeled costs and future evidence.

## 2.5 Proposed solution

The team chose serverless AWS services because the backend only needs to authenticate players and read or write saves. The 3D game still runs in the browser, so the project does not need a dedicated game server. Cognito handles sign-in, API Gateway and Lambda handle requests, and on-demand DynamoDB stores a backup for each account.

The Vercel web game reads its existing local checkpoint. A signed-in player explicitly selects Back up, reads the prior revision and uploads V3. On a browser without a valid local checkpoint, the main Continue action can resume the signed-in account's valid cloud checkpoint. The explicit Cloud continue action remains available. Both pass the checkpoint to the existing replay pipeline. The verified acceptance path is manual; optional autosave in the current source is not a prerequisite.

## 2.6 Current product architecture

The pnpm workspace contains Vite game code under **apps/game**, a separate landing application, and shared TypeScript types. Chapter 1 begins in Alex's room. The browser reducer drives progression and can replay an accepted action log; Lambda validates backup data but does not run the 3D scene. The reproducible workshop source is **8ec0b60**; see [the source setup](../5-workshop/5.3-understanding-scammaze/).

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
| AWS Budgets | The demo account has a USD 1 monthly alert, separate from the application stack. |

Cognito issues the token; the browser then sends save requests to API Gateway. API Gateway checks access before forwarding the request to Lambda, which works with the account’s item in DynamoDB. CloudFront asset delivery, analytics, AI endpoints and multi-region replication are out of scope. [Architecture walkthrough](../5-workshop/5.4-architecture/).

## 2.8 Security and risks

Use Cognito code grant with PKCE and a required access-token scope on all routes. The Lambda chooses a slot from JWT sub rather than any player ID supplied in the request. It rejects incompatible or oversized saves (50 KiB maximum), and DynamoDB checks the expected revision before change. Use dummy thesis text and do not log checkpoint data. A cloud outage does not disable guest/local play.

## 2.9 Cost estimate

The [Singapore cost calculation](../5-workshop/5.11-monitoring-and-cost/) models 20 test users, 1,500 application calls and up to 3,000 HTTP calls with CORS preflights. Modeled cost is approximately **USD 0.0218/month**, before other free tiers and credits and conditional on included Cognito Lite MAUs. This excludes Vercel, taxes, egress beyond the applicable account-wide allowance, optional alarms and out-of-scope services. It is not an invoice or measured spend. The demo account’s AWS Budgets alert is not a spending cap; the estimate does not include an operational CloudWatch alarm, which was not deployed.

The [saved AWS Pricing Calculator estimate](https://calculator.aws/#/estimate?id=0e0587cd334e3c2d6497d2ff1ce88f8f9cb22791) displays USD 0.02/month for the five priced items; see the Workshop for scope and rounding.

## 2.10 Proposed delivery timeline

This is the **proposed schedule for the FCAJ internship**, not a record of work performed or of actual acceptance dates.

| Planned dates | Work | Expected deliverable |
| --- | --- | --- |
| 12–23 Oct 2026 | Define the cross-browser checkpoint problem and assess relevant AWS services. | Lab scope, technical requirements and rules for test data. |
| 2–13 Nov 2026 | Design sign-in, checkpoint access and account-level authorization. | Preliminary architecture, API contract and test plan. |
| 23 Nov–4 Dec 2026 | Prepare the game integration and trial the infrastructure in a sandbox. | Integrated demo, SAM template and configuration guide. |
| 7–11 Dec 2026 | Exercise sign-in, save/restore, account isolation and CloudWatch monitoring. | Acceptance cases, evidence to collect and a cost estimate. |
| 14–18 Dec 2026 | Finalize bilingual instructions, reconcile the diagram with the demo and prepare submission evidence. | Workshop, evidence pack and project summary. |

Actual deployment dates, observations and measurements are recorded separately in [Results and evidence](../5-workshop/5.15-results/).

## 2.11 Expected outcomes

A learner can reproduce deployment, explain the scope of each AWS service, verify account separation, and resume a checkpoint using another browser. The work distinguishes observed outcomes, mocked tests, and estimated costs.

## 2.12 References

[Game demo](https://scammaze-fcaj-demo.vercel.app/) · [Pinned source](https://github.com/teehihi/scam-maze-v2/tree/8ec0b60d756dd59b5bccf836af62536d9d41bc98) · [Workshop](../5-workshop/) · [Cognito authorization endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) · [HTTP API JWT](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) · [DynamoDB condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html) · [AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html).
