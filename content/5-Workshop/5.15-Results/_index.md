---
title: "Results and evidence"
weight: 15
chapter: false
pre: " <b> 5.15. </b> "
---

## Verified on 19 December 2026

[Playable Vercel demo](https://scammaze-fcaj-demo.vercel.app/) · [Reproducible source at ffe6117](https://github.com/teehihi/scam-maze-v2/tree/ffe6117f28b69976312d59be58e359886067d08a) · [Redacted CLI results](https://teehihi.github.io/scammaze-fcaj-workshop/evidence/scammaze-cloud-save-cli.txt).

| Check | Observation |
| --- | --- |
| CloudFormation / AWS | Singapore stack UPDATE_COMPLETE. Lambda nodejs22.x, x86_64, index.handler, 256 MB, 10 s; DynamoDB ACTIVE/on-demand; logs retained seven days. |
| JWT and CORS | Three scoped JWT routes. Missing and intentionally invalid tokens both returned 401. Both allowed origins returned 204 with the matching allow-origin; the unlisted origin returned 204 without that header. |
| Cognito | Sign-in and Sign up opened. Email verification is configured; code delivery was not tested. |
| Code | Six mock contract tests, typecheck and SAM lint passed. Cross-account misuse and stale revision cases were mocked. |
| Frontend | The public restore used the verified Production frontend with the bottom-right controls. Pinned source **ffe6117** is the code-equivalent release with optional session autosave and Save now; the autosave flow has not been validated in the public browser. |

## Restore in a separate browser

The team opened the public game in a separate browser, observed local **CONTINUE** disabled, and reused an existing Cognito session for synthetic account A. **Cloud continue** offered the checkpoint saved **19 December 2026, 16:57:30 ICT**. After confirmation, Alex returned to his room facing the desk, with **₫2,500,000** and **60%** thesis progress. The objective showed **TYPE TWO SENTENCES OF YOUR THESIS**; the game clock continued from around **17:00**. This verifies a different browser/origin, not a fresh password exchange or a second physical device.

## Evidence still to collect

AWS Console screenshots and a team-authored draw.io diagram are not yet incorporated. Capture the live B-browser check and a physical-device pair if demonstrating those cases. The CLI record and mock tests do not substitute for them.

[Acceptance tests](../5.12-testing/) · [Monitoring and modeled cost](../5.11-monitoring-and-cost/).
