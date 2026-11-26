---
title: "Designing Cloud Save and Learning Analytics with Lambda and DynamoDB"
weight: 3
chapter: false
pre: " <b> 3.3. </b> "
menuTitle: "Blog 3"
---

{{% notice warning %}}
Status: Draft — Not yet published
{{% /notice %}}

- Publication URL — [EVIDENCE REQUIRED: Article link]
- Publication date — [EVIDENCE REQUIRED: Date published]
- AWS Study Group link — [EVIDENCE REQUIRED: Group post URL]
- Screenshot evidence — [EVIDENCE REQUIRED: Approved publication capture]


## Introduction and problem

A local save can resume a chapter on the same browser origin. Optional synchronization introduces conflicting edits, content version changes and data ownership. Learning analytics raises another question: which observations help measure the exercise while collecting as little as possible?

## Technical concepts and proposed architecture

**PLANNED.** API Gateway validates Cognito access tokens before routing authorized cloud requests. Lambda derives partition scope from the token subject. A checkpoint item carries the chapter key, format and content versions, and a server-controlled revision. DynamoDB checks the expected revision before updating. Milestones may be batched and deduplicated by an event ID, with aggregate reporting and bounded retention after a privacy review.

## Implementation, security and cost

Test absent saves, stale revisions, malformed envelopes and retries. Keep conflicting local saves recoverable and choose explicit resolution when devices diverge. Request a small set of permissions per route. Exclude free text, device data and raw action logs from analytics. Use aggregate counts by chapter and event type with test data first.

Estimate read and write units using real item size and access frequency. Include extra writes for deduplication where needed. Avoid per-frame events and repeated writes for the same milestone. Measure CloudWatch ingestion and set a retention policy.

## Learning outcomes

A reader should be able to explain how tokens establish ownership, conditional writes prevent data loss, and minimization influences both privacy and operating cost.

## References

- [Local save contract](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/saveGame.ts)
- [API Gateway JWT authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html)
- [DynamoDB condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html)
