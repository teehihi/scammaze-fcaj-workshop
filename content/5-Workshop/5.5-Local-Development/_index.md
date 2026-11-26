---
title: "Local Development"
weight: 5
chapter: false
pre: " <b> 5.5. </b> "
---

## Install

Use the pinned source revision and run the commands from the workspace root. If you only need runtime assets and Git LFS is installed, you can prefix the clone and checkout commands individually with `GIT_LFS_SKIP_SMUDGE=1` to skip fetching authoring models. The runtime files under `apps/game/public` are tracked separately.


```bash
git clone https://github.com/teehihi/scam-maze.git
cd scam-maze
git checkout 307619b0b9ccf1fd00b0c01b6400494835d899c5
pnpm install --frozen-lockfile
```

## Run the applications

- Game: `pnpm dev:game`. Open the loopback address Vite prints for port **5174**. Select **New Game** and complete the prologue to reach Chapter 1.
- Landing: in a second terminal, run `pnpm dev:landing`. Vite normally starts on **5173**. Open the address printed by Vite if the port changes.
- Use `pnpm --filter @scammaze/game test` to run the game suite specifically.

## Test and build


```bash
pnpm test
pnpm typecheck
pnpm build:landing
pnpm build:game
```

`pnpm build` also builds the entire workspace. The two Vite outputs are `apps/landing/dist` and `apps/game/dist`. To serve one built application for a local smoke check, run `pnpm --filter @scammaze/game preview` or `pnpm --filter @scammaze/landing preview`. Use the URL printed in the terminal.

References: [workspace scripts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/package.json), [game scripts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/package.json), [landing scripts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/landing/package.json).
