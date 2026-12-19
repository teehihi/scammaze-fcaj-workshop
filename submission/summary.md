# SCAMMAZE — FCAJ Project Summary

## Problem statement

SCAMMAZE lets learners practice recognizing social-engineering pressure in a first-person simulation. Its original browser checkpoint worked on one browser profile and origin. Learners who changed browsers or devices could not resume the same checkpoint. The project needed optional, account-scoped progress storage without making sign-in a requirement to play.

## Proposed Solution

The shipped Vite game is served on Vercel. Guests keep local progress. Signed-in players can explicitly back up one compatible checkpoint to AWS; session autosave is optional. On another browser without a valid local checkpoint, the main Continue action can resume the account's cloud checkpoint. The server derives ownership from the verified Cognito access token and prevents stale writes using a DynamoDB conditional expression.

## End to end workflow

1. The browser loads the game over HTTPS and writes compatible checkpoints to local storage.
2. A player who opts into Cloud Save signs in through Cognito Hosted UI. The browser exchanges the authorization code with PKCE and uses the scoped access token to call the API.
3. For a manual backup, the browser reads the existing checkpoint revision, asks for confirmation, then sends a PUT. API Gateway verifies the JWT and scope. Lambda validates the V3 envelope and updates the DynamoDB item for the authenticated account only if the expected revision still matches.
4. After the same account signs in on a clean browser, a GET fetches its checkpoint. Continue resumes it only if the save is compatible. An existing valid local checkpoint takes precedence on the main menu; the Cloud Save menu can explicitly select the remote checkpoint.
5. The demo verified a cross-browser restore of the same room and thesis objective. The API independently returned 401 without a valid token. See the Workshop results for the distinction between observed and simulated tests.

## AWS service Responsibilities

| Service | Responsibility |
| --- | --- |
| Amazon Cognito | Hosted sign-in, email-verification configuration, and scoped access tokens. |
| Amazon API Gateway | HTTP API for GET, PUT and DELETE /v1/save; JWT authorizer and exact CORS origins. |
| AWS Lambda | Checkpoint validation and access to the authenticated user's item; no gameplay rendering. |
| Amazon DynamoDB | One checkpoint slot per verified subject; conditional writes using a revision. |
| AWS IAM | Scoped Lambda role for save-table access and logging. |
| AWS Budgets | Account-level monthly cost budget of USD 1; notifications are not an operational alarm or a spending cap. |
| Amazon CloudWatch | Lambda logs with seven-day retention and service metrics. |
| AWS CloudFormation / AWS SAM | Repeatable deployment. The private SAM S3 bucket stores deployment artifacts, not game assets or player checkpoints. |

## Additional

- [Demo](https://scammaze-fcaj-demo.vercel.app/) · [Production source at 8ec0b60](https://github.com/teehihi/scam-maze-v2/tree/8ec0b60d756dd59b5bccf836af62536d9d41bc98) · [Workshop](https://teehihi.github.io/scammaze-fcaj-workshop/vi/5-workshop/) · [Verification results](https://teehihi.github.io/scammaze-fcaj-workshop/vi/5-workshop/5.15-results/).
- The game and guest mode do not depend on CloudFront or a public S3 game origin. The deployment uses the Singapore region. The team submits its editable architecture XML separately.

## Cost

The [detailed Singapore cost model](https://teehihi.github.io/scammaze-fcaj-workshop/vi/5-workshop/5.11-monitoring-and-cost/) estimates **USD 0.0218/month** for 20 direct-sign-in users making 25 manual backups and 25 restores each, with an allowance for up to 3,000 HTTP requests including CORS preflights and 1,500 Lambda invocations. Representative DynamoDB item size is 21 KiB, including metadata. The model includes API Gateway, Lambda, DynamoDB, CloudWatch Logs and SAM artifact storage. Cognito Lite is estimated at zero only if the account qualifies for the published MAU allowance. This is a workload estimate, not an invoice; it excludes Vercel, tax and data transfer beyond the applicable aggregate allowance.

The [saved AWS Pricing Calculator estimate](https://calculator.aws/#/estimate?id=0e0587cd334e3c2d6497d2ff1ce88f8f9cb22791) displays **USD 0.02/month** and **USD 0.24 for 12 months** for the five priced items in Singapore. It rounds the displayed figures, uses its own storage assumptions, and does not include a Cognito line item.
