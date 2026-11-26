---
title: "Troubleshooting"
weight: 13
chapter: false
pre: " <b> 5.13. </b> "
---

## Current project behavior

| Symptom | Source-backed diagnostic and next step |
| --- | --- |
| Direct room route lacks Chapter 1 flow | Use **New Game** and the neighborhood prologue. Direct `/roomv2` selects a standalone scene. |
| Continue reports an old save | Inspect the supported format and content version. The adapter treats older formats as incompatible. Keep any copy you need before explicitly clearing progress. |
| Continue is absent after a reload | Check same browser origin and whether storage is blocked. The adapter treats inaccessible storage as a missing save. |
| WebGL scene fails to initialize | Check browser WebGL support and hardware acceleration. The game contains a capability guard and a fallback path. |

References: [routes and startup](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/app/App.tsx), [WebGL checks](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/loading/deviceCapabilities.ts), [save error handling](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/saveGame.ts).

## PLANNED — AWS issue log

| Hypothesis | Inspect | Actual outcome |
| --- | --- | --- |
| CloudFront returns an error for assets | Object key, MIME, OAC, bucket policy and distribution status. | [EVIDENCE REQUIRED: Reproduction and verified fix] |
| Signed-in request fails | API status, route scopes, token issuer and redacted request ID. | [EVIDENCE REQUIRED: Reproduction and verified fix] |
| Checkpoint update returns a conflict | Expected versus stored revision and client resolution. | [EVIDENCE REQUIRED: Reproduction and verified fix] |
