---
title: "Understanding SCAMMAZE"
weight: 3
chapter: false
pre: " <b> 5.3. </b> "
---

## Workspace map

| Source | Responsibility |
| --- | --- |
| [apps/landing/src/App.tsx](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/landing/src/App.tsx) | Standalone landing portal and product presentation. |
| [apps/game/src/app/App.tsx](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/app/App.tsx) | Game entry, route handling, loading, settings, and session transitions. |
| [apps/game/src/game/core/GameCanvas.tsx](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/core/GameCanvas.tsx) | Three.js rendering through React Three Fiber. |
| [packages/shared-types/src/index.ts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/packages/shared-types/src/index.ts) | Shared TypeScript contracts. |
| [apps/game/src/game/narrative/reducer.ts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/narrative/reducer.ts) | Deterministic narrative state transitions and accepted actions. |
| [apps/game/src/game/narrative/chapter1/scenario.ts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/narrative/chapter1/scenario.ts) | Chapter 1 scenario definition. |
| [apps/game/src/game/saves/saveGame.ts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/saveGame.ts) | Browser localStorage adapter and versioned save parsing. |
| [apps/game/src/game/saves/chapterProgress.ts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/chapterProgress.ts) | Validation and action replay for restored progression. |

## Trace a playthrough

From the menu select **New Game**. The neighborhood prologue leads to the apartment where the story runs. Inspect clues and device records and compare them to the caller’s claims. Follow how evidence, deductions, and decisions shape the debrief. Chapter 1 is reached through the game flow. Direct `/roomv2` is a separate room route.

The v3 save includes `formatVersion`, `contentVersion`, a checkpoint, and a bounded list of accepted actions. An old content revision is flagged as incompatible. A browser that blocks storage can still run the game, with limited ability to continue later.

## Existing tests

The project uses Vitest for unit, component and property tests. Start with [Chapter 1 playthroughs](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/narrative/chapter1/playthroughs.test.ts) and [checkpoint replay](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/chapterProgress.test.ts). Compare these to browser-level checks in the validation lesson.
