---
title: "Cloud Save architecture"
weight: 4
chapter: false
pre: " <b> 5.4. </b> "
---

## Deployed architecture

[SCAMMAZE](https://scammaze-fcaj-demo.vercel.app/) runs on Vercel. Cloud Save runs in AWS Asia Pacific (Singapore), `ap-southeast-1`, in the `scammaze-fcaj-cloud-save` stack. Guests can play and save locally in the browser. Signing in lets a player back up their progress to AWS and continue from another browser.

{{< figure src="images/workshop/scammaze-aws-architecture.png" alt="Deployed SCAMMAZE Cloud Save architecture showing the browser, Vercel, Cognito, API Gateway, Lambda, DynamoDB, CloudWatch and AWS Budgets" caption="Deployed SCAMMAZE Cloud Save architecture." >}}

## Sign-in, backup and restore

1. **Sign in.** The browser opens the Amazon Cognito sign-in page. After authentication, the app uses Authorization Code Grant with PKCE to exchange the code for an access token.
2. **Back up.** The browser reads the current checkpoint with **GET /v1/save**. After the player confirms, it sends **PUT /v1/save** with the new checkpoint and its expected `revision`. API Gateway verifies the token and `scammaze-save/progress` scope before invoking Lambda. Lambda validates the checkpoint and stores it under the verified account identifier (`sub`), not an ID provided by the player. If the checkpoint has changed in the meantime, the API returns **409** instead of overwriting it. Cloud autosave is off by default. If enabled, the game uses the same API at checkpoints during that sign-in session.
3. **Continue.** After the same account signs in on another browser, **GET /v1/save** retrieves its checkpoint. If the cloud checkpoint is compatible and no valid local save exists, **Continue** uses the cloud checkpoint. Otherwise, **Continue** prefers the local save; the player can still select the cloud checkpoint from the **Cloud save** menu.
4. **Delete.** **DELETE /v1/save** removes only the signed-in account’s cloud checkpoint and leaves the browser’s local save untouched.

## Component responsibilities

| Component | Role in SCAMMAZE |
| --- | --- |
| Vercel | Hosts the web game. Player cloud saves are stored in AWS, not in Vercel. |
| Amazon Cognito | Email registration and verification, and access token issuance. |
| Amazon API Gateway | Serves the three methods on `/v1/save`, verifies JWTs and scopes, throttles requests and allows only configured CORS origins. |
| AWS Lambda and IAM | Validates checkpoints and uses a scoped IAM role to read, write and delete only in the save table. |
| Amazon DynamoDB | Stores one checkpoint per account, using `sub` as the partition key. The table uses On-demand capacity and checks `revision` on writes and deletes. |
| Amazon CloudWatch Logs | Retains the Lambda execution logs for seven days. |
| AWS Budgets | Tracks a USD 1 monthly budget. Alerts do not stop the service. |
| AWS SAM and CloudFormation | Package the Lambda function and deploy the stack. The SAM-managed S3 bucket stores deployment artifacts. |

[See configuration and demo verification screenshots](../5.15-results/).
