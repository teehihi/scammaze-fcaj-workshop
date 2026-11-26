---
title: "Testing and Validation"
weight: 12
chapter: false
pre: " <b> 5.12. </b> "
---

Run local checks from the pinned source snapshot (`307619b0b9cc`), recording environment, command, and result. Use fresh test accounts for future cloud verification.

| Check | Reproduction and expected result | Status / evidence |
| --- | --- | --- |
| Frontend automation | `pnpm test` and `pnpm typecheck`. Vitest and workspace type checking exit 0. | **VERIFIED** — Type check passed. Default test retries reported 2,501 of 2,502 passing on the latest attempt with one 5 s timeout. With `pnpm --filter @scammaze/game test --testTimeout=15000`, all 2,502 tests across 278 files passed. |
| Frontend builds | `pnpm build:landing` and `pnpm build:game`. Both produce Vite dist directories. | **VERIFIED** — Both builds exited 0 with Node 22.20.0 and pnpm 10.26.0. |
| Dev server smoke | `pnpm dev:landing` and `pnpm dev:game`. Both return their HTML entry over loopback. | **VERIFIED** — Both apps returned their own HTML entry. The game also served a binary glTF runtime model. |
| Chapter 1 browser play | Start New Game, reach Chapter 1, collect evidence, reach debrief, then reload and exercise Continue. | **EVIDENCE REQUIRED** — Browser and gameplay capture. |
| Delivery | Verify CloudFront HTTPS, a known deep link and missing assets, then test anonymous S3 denial. | **PLANNED** — Headers and denial evidence. |
| Identity and saves | Sign in with two users, test isolation, missing/invalid token and conditional conflict. | **PLANNED** — Redacted request and result pairs. |
| Guest resilience | Disable network to the sync API and confirm gameplay and saved checkpoint are recoverable. | **PLANNED** — Browser capture. |
| Monitoring and cleanup | Trigger a test alarm, review billing after usage appears and verify lab inventory after cleanup. | **PLANNED** — Alert, sanitized cost view and teardown inventory. |

For future runs attach the commit hash, environment, expected result, observed result, and redacted evidence for each row.
