---
title: "DynamoDB and Cognito"
weight: 9
chapter: false
pre: " <b> 5.9. </b> "
---

{{% notice warning %}}
**PLANNED** — This lab describes the intended AWS implementation. Record observed results after deployment.
{{% /notice %}}


## Identity and access

Use a Cognito user pool with a public browser client, registered callback/logout origins and PKCE. Require a suitably scoped access token on cloud routes. Treat the verified token subject as the user ID within the selected pool. Cloud saves remain opt-in and guest sessions use local storage.

## Candidate persistence model

| Item | Key and attributes |
| --- | --- |
| Checkpoint | Partition key `USER#<subject>`, sort key `CHAPTER#<chapterId>`. Store payload, format/content versions, revision, and server timestamp. |
| Optional milestone | Key within the authenticated user partition, scoped by event ID. Store approved event type, chapter, and expiry after privacy and retention review. |

Read a single checkpoint or query by authenticated partition. Create only if absent and update only if the expected revision matches. For a lost response, fetch the server revision before retrying. Compare compatible local and remote versions. On conflict, preserve both candidates until the player resolves the choice. Clearing one device’s local storage should have its own explicit behavior.

Test account A and account B against independent saves. Confirm switching users removes any previous account data from the UI. Decide consent, deletion, retention and restore behavior before enabling analytics.

[EVIDENCE REQUIRED: Key design, authenticated load/save trace, conflict and cross-account isolation tests]

References: [Cognito authorization endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) and [DynamoDB conditional writes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html).
