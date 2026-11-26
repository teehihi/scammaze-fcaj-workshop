---
title: "Proposal"
weight: 2
chapter: false
pre: " <b> 2. </b> "
---

## 2.1 Introduction

SCAMMAZE is a first-person 3D narrative simulation that teaches people to recognize and respond to social engineering. Its fictional neighborhood and apartment put clues, everyday tasks, and suspicious messages in the same environment. The proposal extends the existing browser experience with optional AWS-hosted delivery and progress synchronization.

## 2.2 Problem statement

A scam can unfold across several contacts. An urgent call creates pressure, and a follow-up can appear to solve the issue while continuing the deception. Passive material can explain these red flags, but gives learners little practice verifying an unexpected claim under pressure. The project turns verification into a sequence of actions the player can practice and review safely.

## 2.3 Target users

University students and young adults are the primary audience, alongside everyday internet users in Vietnam and elsewhere. Educators and awareness facilitators could use the bilingual chapter as a guided exercise followed by discussion. The proposed account flow is optional, so participants can try the core exercise as guests.

## 2.4 Objectives

- **Educational.** Practice pausing under pressure, comparing digital claims with independent evidence, and choosing an appropriate verification channel. Use the debrief to explain the decision and the evidence behind it.
- **Product.** Preserve a coherent 3D investigation with bilingual interactions, meaningful decisions, and recoverable progress. Keep guest play usable even when the optional cloud layer is unavailable.
- **Cloud engineering.** Deliver versioned builds via HTTPS, isolate each signed-in user’s data, and make the cloud lab reproducible with infrastructure as code, monitoring, budget alerts, and teardown evidence.

## 2.5 Proposed solution

Players explore, encounter a suspicious contact, review device records or physical clues, make a decision, and review the resulting timeline. Chapter 1, *The Urgent Call*, stages a fictional bank-security call and a second deception that looks like the remedy. Evidence and deductions inform branching outcomes and a forensic debrief. Optional future progress sync is limited to checkpoints. Learning analytics would start with a small allowlist of milestones and aggregate counts after a privacy review.

## 2.6 Current product architecture

**IMPLEMENTED.** The pnpm workspace contains a React/Vite landing portal (`apps/landing`), a separate React/Vite game (`apps/game`), and shared TypeScript contracts (`packages/shared-types`). Three.js, React Three Fiber and Drei render scenes in the game. React hosts the interaction surfaces and i18next supplies English and Vietnamese strings. A deterministic TypeScript reducer handles accepted narrative actions independently of scene rendering.

Chapter 1 starts from **New Game** through the neighborhood prologue and into the apartment. The save adapter uses browser `localStorage`. Its v3 envelope includes a scenario content version and a bounded action history. **Continue** restores a compatible checkpoint through validation and replay. Progress belongs to the browser origin. Authentication, cross-device sync and centralized analytics are **PLANNED**.

## 2.7 Proposed AWS architecture

| Component | Planned responsibility |
| --- | --- |
| Amazon S3 and Amazon CloudFront | Store versioned frontend assets in a private S3 origin and distribute them over HTTPS via CloudFront with Origin Access Control. |
| Amazon Cognito | Sign in through a user pool and issue access tokens for optional cloud features. |
| Amazon API Gateway and AWS Lambda | Authenticate and throttle the HTTP API, then invoke small handlers for checkpoint reads, writes and allowed learning milestones. |
| Amazon DynamoDB | Evaluate on-demand storage keyed by trusted user identity, with conditional writes to prevent silent overwrites. |
| Amazon CloudWatch and AWS Budgets | Observe errors, latency and throttling, manage log retention, and alert on actual or forecast spend. |
| AWS IAM and AWS SAM | Limit deployment and runtime permissions and version the environment definition in the SCAMMAZE repository. |

The game loads from CloudFront and continues to process decisions in the browser. A signed-in player can load or sync a checkpoint through API Gateway. Lambda validates the request and derives the data key from the verified token before accessing DynamoDB. Delivery failures and sync failures have separate recovery paths.

## 2.8 Security and risks

- Restrict the S3 origin to the CloudFront distribution. Require HTTPS and restrict API CORS to intended app origins. Use authorization code flow with PKCE for the browser client.
- Require route scopes and an access token. Validate JWT issuer, audience or client ID and expiry, then use the verified subject for ownership. Test with two independent accounts and reject any attempt to select a different owner.
- Use scoped IAM roles for deployment and runtime, capped schema-validated checkpoints, conditional revisions, encryption at rest, and a short log retention period. Exclude tokens, contact data and full payloads from logs.
- Keep local progress if cloud sync fails or returns a version conflict. Measure real 3D payloads, cache hashed assets, and check direct links and missing files before releasing a build.

## 2.9 Cost estimation

**PLANNED.** The [project FinOps baseline](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/finops/COST_ESTIMATION.md) models three months in Singapore (`ap-southeast-1`). The conservative middle month assumes 300 monthly active users, 1,200 sessions, 300,000 API requests, 5 GB of S3 assets, 2 GB of DynamoDB storage and 15 GB of CDN egress. These are sizing inputs. Local-first gameplay may substantially reduce API traffic.

| AWS service / category | Month 1 | Month 2 | Month 3 | Total (USD) |
| --- | ---: | ---: | ---: | ---: |
| AWS Lambda | 0.34 | 0.57 | 0.80 | 1.71 |
| API Gateway HTTP API | 0.18 | 0.30 | 0.42 | 0.90 |
| DynamoDB On-Demand | 0.59 | 0.84 | 1.09 | 2.52 |
| Amazon S3 Standard | 0.14 | 0.17 | 0.20 | 0.51 |
| CloudFront CDN egress | 1.09 | 1.82 | 2.55 | 5.46 |
| CloudWatch Logs & Metrics | 2.91 | 2.91 | 2.91 | 8.73 |
| Amazon Cognito | 0.00 | 0.00 | 0.00 | 0.00 |
| Other AWS data transfer | 0.27 | 0.45 | 0.63 | 1.35 |
| Contingency and testing reserve | 3.00 | 2.50 | 2.00 | 7.50 |
| **Total** | **8.52** | **9.56** | **10.60** | **28.68** |

The total comprises **$21.18** estimated service cost and **$7.50** reserve. Under the project’s $200 promotional credit assumption, the modeled balance is $171.32. Verify eligibility, expiry, Cognito tier, log ingestion, egress and exclusions in the intended account. Domain, DNS, taxes and optional AI are outside the baseline. The table records estimates only. Actual charges remain **EVIDENCE REQUIRED** after deployment.

- [AWS Pricing Calculator](https://calculator.aws/) estimate permalink — [EVIDENCE REQUIRED: Shareable estimate]
- Estimate screenshots — [EVIDENCE REQUIRED: Service inputs and total]

## 2.10 Implementation roadmap

| Stage | Status and exit evidence |
| --- | --- |
| Existing game | **IMPLEMENTED** — Chapter 1, deterministic narrative logic, bilingual UI and local saves. Use the source revision and repeatable local checks. |
| Workshop website | **IMPLEMENTED** — Bilingual Hugo documentation and a validation and deployment workflow. Pages publication requires separate confirmation. |
| AWS backend | **PLANNED** — Decide save contract, DynamoDB access patterns and permissions. Implement the cloud components in the source project. |
| Integration | **PLANNED** — Connect sign-in and explicit milestone sync while retaining guest saves and conflict recovery. |
| Testing and deployment | **PLANNED** — Deploy a small lab, verify delivery, isolation and alarms, then capture redacted evidence. |
| Final validation | **PLANNED** — Compare measured costs with the estimate, verify cleanup, and complete owner-authored diagram and submission evidence. |

[PERSONAL INPUT REQUIRED: Review dates, milestone owners and target submission date]

## 2.11 Expected outcomes

A learner should be able to articulate why a claim is suspicious and show how to confirm it through an independent channel. A workshop participant should be able to explain the browser/cloud boundary, repeat the deployment in a lab, demonstrate user isolation, and reconcile observed traffic and spend with the assumptions. Use the debrief and a test matrix to assess those outcomes when validated.

## 2.12 References

- SCAMMAZE [product and gameplay overview](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/README.md), [product positioning](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/product/PRODUCT_POSITIONING.md), and [architecture planning notes](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/architecture/OVERVIEW.md).
- [Narrative reducer](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/narrative/reducer.ts) and [local save adapter](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/saveGame.ts).
- [CloudFront origin access control](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html), [API Gateway JWT authorization](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html), [Cognito authorization endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html), and [DynamoDB condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html).
- [AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html), [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html), and [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html).
