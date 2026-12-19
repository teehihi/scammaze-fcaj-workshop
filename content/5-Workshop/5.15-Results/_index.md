---
title: "Results and evidence"
weight: 15
chapter: false
pre: " <b> 5.15. </b> "
---

## Verified on 19 December 2026

[Playable Vercel demo](https://scammaze-fcaj-demo.vercel.app/) · [Reproducible source at 2e7c2fb](https://github.com/teehihi/scam-maze-v2/tree/2e7c2fb31b91504298e6a9995f9a1eec53588d45) · [Redacted CLI results](https://teehihi.github.io/scammaze-fcaj-workshop/evidence/scammaze-cloud-save-cli.txt).

| Check | Observation |
| --- | --- |
| CloudFormation / AWS | Singapore stack UPDATE_COMPLETE. Lambda nodejs22.x, x86_64, index.handler, 256 MB, 10 s; DynamoDB ACTIVE/on-demand; logs retained seven days. |
| JWT and CORS | Three scoped JWT routes. Missing and intentionally invalid tokens both returned 401. Both allowed origins returned 204 with the matching allow-origin; the unlisted origin returned 204 without that header. |
| Cognito | The Cognito sign-in page links to Sign up, and the registration flow reaches the verification prompt. The images do not show the email or its code. |
| Code | Six mock contract tests, typecheck and SAM lint passed. Cross-account misuse and stale revision cases were mocked. |
| Frontend | Production served **2e7c2fb** at the first check, and its menu loaded in the browser. Twenty focused tests and type checking passed for the Continue change, covering lookup after sign-in, preference for a valid local checkpoint, and no local write on sign-in. The acceptance screenshots separately show Continue availability, the restored scene and the no-save state. |

## Lab CloudWatch measurements

Observation window: **19 December 2026, 16:30–18:30 ICT** (09:30–11:30 UTC). CloudWatch recorded **8 invocations**, **0 Lambda execution errors**, and a **maximum duration of 412.98 ms** for the demo stack's function. The aggregate describes this test window and does not imply every HTTP response was 2xx. The log group's retention is **7 days**. No alarm with the demo stack name prefix was found; the monitoring section's alarm exercise is not a deployed and tested alarm.

## Restore in a separate browser

The team opened the public game in a separate browser, observed local **CONTINUE** disabled, and reused an existing Cognito session for synthetic account A. **Cloud continue** offered the checkpoint saved **19 December 2026, 16:57:30 ICT**. After confirmation, Alex returned to his room facing the desk, with **₫2,500,000** and **60%** thesis progress. The objective showed **TYPE TWO SENTENCES OF YOUR THESIS**; the game clock continued from around **17:00**. This verifies a different browser/origin, not a fresh password exchange or a second physical device.

## Acceptance screenshots from the demo

In the GoGi run, A1 opened the save confirmation. A2 showed an available **Continue** and returned to GoGi. Account B saw a no-cloud-save message and its **Continue** stayed disabled. The screenshots document browser sessions, not a two-physical-device test.

- [Stack deployment](../5.6-aws-preparation/) and [Vercel configuration](../5.7-s3-cloudfront/).
- [API Gateway and Lambda](../5.8-api-gateway-lambda/), [Cognito and DynamoDB](../5.9-dynamodb-cognito/), [CloudWatch and AWS Budget](../5.11-monitoring-and-cost/).
- [Backup, restore and account B screenshots](../5.12-testing/).
