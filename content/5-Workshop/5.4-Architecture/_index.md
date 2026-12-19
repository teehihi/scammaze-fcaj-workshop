---
title: "Cloud Save architecture"
weight: 4
chapter: false
pre: " <b> 5.4. </b> "
---

### Read and write paths

1. Game menu signs A into Cognito using authorization code + PKCE S256. The browser receives an access token.
2. Backup: web client requests the current slot, shows the overwrite/consent prompt, then calls **PUT /v1/save** with expected revision and valid game save. API Gateway rejects an unauthorized token before Lambda.
3. Lambda validates/replays the save and conditionally writes the slot under the authenticated **sub**. A stale revision yields **409** instead of overwriting another device's update.
4. Continue: **GET /v1/save** loads the same account's slot. The player confirms; the game adopts the existing Chapter 1 restore flow. **DELETE /v1/save** removes only that cloud slot and also checks revision.

| Part | Responsibility |
| --- | --- |
| Vercel | Serves the SCAMMAZE V2 web game. It does not store player saves. |
| Amazon Cognito | Email-verified self-registration on the public demo; new sandboxes are closed by default. Code grant + PKCE and a time-limited access token. |
| Amazon API Gateway | Only the three HTTPS methods on /v1/save, JWT issuer/audience/scope checks, exact CORS and route throttling. |
| AWS Lambda | Validates V3 and replays using game rules; identifies the slot using the verified token sub and applies revision checks. |
| Amazon DynamoDB | One encrypted-at-rest on-demand save slot per Cognito account, keyed by sub. |
| AWS IAM | Function role can read, write, and delete in the one save table and write scoped logs. |
| Amazon CloudWatch Logs | Function reports retained for seven days; no explicit save, email, or token logging. |
| AWS SAM / CloudFormation | Packages and provisions the stack. Staging S3 is not a game asset origin. |

Use this table to explain the design in your own words. A team-authored draw.io/ XML diagram is a separate submission. User tenancy is enforced in Lambda on the verified subject rather than inferred from a submitted player ID. No asset CDN, background analytics, cross-device live sync or multi-region recovery is included. Session autosave is optional and uses the same checkpoint API.
