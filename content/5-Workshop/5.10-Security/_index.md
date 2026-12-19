---
title: "Data security"
weight: 10
chapter: false
pre: " <b> 5.10. </b> "
---

| Control | How to check it |
| --- | --- |
| No frontend secrets | VITE_ values are public URLs/IDs, not AWS credentials, a Cognito client secret, or a token. |
| Per-account access | Gateway requires a Cognito access token bearing scammaze-save/progress. Lambda uses only verified claims for sub, not a userId in the request. See [step 5.12](../5.12-testing/). |
| Stale write protection | Conditional write/delete matches revision or returns 409 without retrying the overwrite. |
| Least privilege | Lambda role permits only GetItem/PutItem/DeleteItem on this table and writes to its scoped log group. No direct browser DynamoDB credentials. |
| Lab privacy | Checkpoints can hold in-game user text. Manual backup and enabling cloud autosave require confirmation. Autosave applies only during that sign-in session. The Lambda function does not log checkpoint contents. |
| Guest fallback | Guest data remains local. Use HTTPS and exact allowed origins. CORS is not a substitute for authorization. |
