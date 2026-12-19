---
title: "Troubleshooting"
weight: 13
chapter: false
pre: " <b> 5.13. </b> "
---

| Symptom | Where to look and what to check |
| --- | --- |
| Vercel game has no cloud button | V2 project Settings → Environment Variables: three valid Production values, HTTPS, apps/game root. Redeploy to rebuild. |
| Local login fails | Use **http://localhost:5174/** rather than IP 127.0.0.1 or a different port. The exact callback string matters. |
| Cognito redirect mismatch | App clients → Login pages: callback/logout must match the hostname and trailing slash; SAM origin inputs omit the slash. |
| 401 or session expired | Sign in again; verify all three routes use the correct issuer, client ID and scope. Do not disable auth. |
| Browser CORS error | API Gateway → CORS: use the exact stable HTTPS origin, not a generated preview hostname. |
| GET 404 | Expected for the first request on a new account. Back up a compatible local save and sign into the same identity. |
| PUT 400/413 | Invalid/incompatible V3 or above 50 KiB. Produce a valid checkpoint; do not erase the local progress to fix a rejection. |
| PUT/DELETE 409 | Another device updated revision. Read current metadata and review before overwriting. |
| Stack rollback | CloudFormation → Events in Singapore: find the first failed resource and check the cause. |
| No log stream | Perform a real game request and allow propagation. Do not log raw saves or tokens. |
