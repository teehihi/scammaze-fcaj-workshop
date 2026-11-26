# SCAMMAZE workshop summary

**DRAFT** for owner review. The report describes the current browser game and a planned AWS extension.

## Problem statement

Scam-awareness training needs to give learners practice recognizing pressure and comparing claims with independent evidence. Passive material can describe warning signs, while a simulated encounter lets a learner act, observe consequences and reflect safely.

## Proposed solution

SCAMMAZE is an English/Vietnamese first-person 3D narrative simulation. Chapter 1 follows a fictional bank-security call and a second deception. The existing game processes decisions locally and saves checkpoints in browser local storage. The workshop proposes AWS delivery and optional cloud saves for signed-in players. Learning milestones are a proposed privacy-reviewed extension.

## End-to-end workflow

1. **IMPLEMENTED** — Start the browser game, explore the neighborhood and apartment, inspect clues, make decisions, and read the debrief. Resume a compatible checkpoint on the same browser origin.
2. **PLANNED** — Build and distribute game assets through CloudFront and a private S3 origin.
3. **PLANNED** — Use Cognito sign-in and a scoped access token for optional checkpoint sync. API Gateway validates the request, Lambda scopes the save to the authenticated user, and DynamoDB applies a conditional update.
4. **PLANNED** — Maintain the lab through AWS SAM and least-privilege IAM. Validate observability with CloudWatch, spend alerts with AWS Budgets, and resource cleanup with an inventory.

## Cost estimation

The [project FinOps baseline](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/finops/COST_ESTIMATION.md) estimates **$28.68** over three months in Singapore (`ap-southeast-1`), with **$21.18** estimated service cost and a **$7.50** reserve. The middle month assumes 300 active users, 1,200 sessions and 300,000 requests. Validate this conservative volume using the measured local-first request rate, 3D asset download size, CloudWatch retention and the account’s credit terms. Domain, DNS, taxes and optional AI are outside the baseline. Actual deployment charges are **EVIDENCE REQUIRED**.

- [EVIDENCE REQUIRED: AWS Pricing Calculator estimate URL]
- [EVIDENCE REQUIRED: Calculator screenshots stored in the approved evidence location]

## Optional additional information

- [SCAMMAZE source](https://github.com/teehihi/scam-maze)
- [Workshop source](https://github.com/teehihi/scammaze-fcaj-workshop)
- [Architecture checklist](architecture-drawio-checklist.md)
- [EVIDENCE REQUIRED: Verified workshop URL, owner-authored diagram, and reproducible AWS demonstration]
