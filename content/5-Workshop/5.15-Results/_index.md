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
| Cognito | Sign-in and Sign up opened. Email verification is configured; code delivery was not tested. |
| Code | Six mock contract tests, typecheck and SAM lint passed. Cross-account misuse and stale revision cases were mocked. |
| Frontend | Vercel Production serves **2e7c2fb**, and its menu loaded in the browser. Twenty focused tests and type checking passed for the Continue change, covering lookup after sign-in, preference for a valid local checkpoint, and no local write on sign-in. The live restore below used **Cloud continue** on the preceding release; a full browser run through the new main Continue is not recorded here. |

## Lab CloudWatch measurements

Observation window: **19 December 2026, 16:30–18:30 ICT** (09:30–11:30 UTC). CloudWatch recorded **8 invocations**, **0 Lambda execution errors**, and a **maximum duration of 412.98 ms** for the demo stack's function. The aggregate describes this test window and does not imply every HTTP response was 2xx. The log group's retention is **7 days**. No alarm with the demo stack name prefix was found; the monitoring section's alarm exercise is not a deployed and tested alarm.

## Restore in a separate browser

The team opened the public game in a separate browser, observed local **CONTINUE** disabled, and reused an existing Cognito session for synthetic account A. **Cloud continue** offered the checkpoint saved **19 December 2026, 16:57:30 ICT**. After confirmation, Alex returned to his room facing the desk, with **₫2,500,000** and **60%** thesis progress. The objective showed **TYPE TWO SENTENCES OF YOUR THESIS**; the game clock continued from around **17:00**. This verifies a different browser/origin, not a fresh password exchange or a second physical device.

## Evidence still to collect

AWS Console screenshots and a team-authored draw.io diagram are not yet incorporated. Capture the live B-browser check and a physical-device pair if demonstrating those cases. The CLI record and mock tests do not substitute for them.

[Acceptance tests](../5.12-testing/) · [Monitoring and modeled cost](../5.11-monitoring-and-cost/).
