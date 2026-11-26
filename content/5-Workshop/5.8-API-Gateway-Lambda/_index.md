---
title: "Backend with API Gateway and Lambda"
weight: 8
chapter: false
pre: " <b> 5.8. </b> "
---

{{% notice warning %}}
**PLANNED** — This lab describes the intended AWS implementation. Record observed results after deployment.
{{% /notice %}}


## Proposed HTTP contract

| Route | Request and expected response |
| --- | --- |
| `GET /v1/chapters/{chapterId}/save` | Read the signed-in user’s checkpoint. Return `200` with revision and save, or `404` for absence. |
| `PUT /v1/chapters/{chapterId}/save` | Accept a schema-validated envelope and expected revision, with zero reserved for initial creation. Return `200` with the new revision or `409` for a stale write. |
| `POST /v1/learning-events` | Optional batch of allowlisted events. Each has a stable ID, chapter ID and event type. Return `202` after durable acceptance or deduplication. |

## Implementation and validation sequence

1. Define routes and shared validation schemas in the separate SCAMMAZE project. Reject malformed bodies and unsupported content versions. Cap body size and action count.
2. Assign access-token scopes for save reads, writes and analytics. Configure CORS for the exact game origin. Derive the authenticated owner from JWT claims.
3. Use scoped Lambda roles and DynamoDB conditional writes. Return a consistent error body with a request ID. Plan `400` invalid input, `401` invalid token, `403` insufficient scope and `429` throttling.
4. Verify with test accounts and a staging origin. Test retry after a timeout, conflict handling and zero calls during guest gameplay. Keep local progress during API errors.

[EVIDENCE REQUIRED: Reviewed contract, staging responses and redacted logs]

Reference: [API Gateway JWT authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html).
