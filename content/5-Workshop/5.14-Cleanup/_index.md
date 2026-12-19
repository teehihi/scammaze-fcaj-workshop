---
title: "Cleanup and rollback"
weight: 14
chapter: false
pre: " <b> 5.14. </b> "
---

1. Roll back the frontend by removing the three variables from the V2 test project and redeploying. Confirm guest play still works. Retain the shared demonstration while judging is pending. For a private sandbox you are allowed to remove, save evidence first, then **CloudFormation → Stacks → [correct stack in Singapore] → Delete → Delete stack**. Inspect Events and confirm **DELETE_COMPLETE**.
2. **Saves** has a **Retain** deletion policy. If authorized to delete the table after verifying it only holds test data, choose **DynamoDB → Tables → [recorded sandbox SaveTable] → Delete**, follow the on-screen confirmation, and verify removal. Inspect remaining log groups and SAM artifacts without deleting shared buckets or other teams' resources. Never delete a live team demo merely to produce a screenshot.

**Screenshot 19 — 19-sandbox-cleanup.png:** optional, only actual cleanup of your own test stack. **Pending / not performed on shared demo.**

[API Gateway pricing](https://aws.amazon.com/api-gateway/pricing/) · [Cognito pricing](https://aws.amazon.com/cognito/pricing/) · [Lambda pricing](https://aws.amazon.com/lambda/pricing/) · [DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/on-demand/) · [CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/).
