---
title: "Get the pinned V2 source"
weight: 3
chapter: false
pre: " <b> 5.3. </b> "
---

## 1. Create a branch from the verified V2 source

Open [teehihi/scam-maze-v2](https://github.com/teehihi/scam-maze-v2) → **Fork → Create fork** in your own GitHub account. Do not fork the old Kiroween **scam-maze** repository. Replace YOUR_GITHUB_USERNAME below; choose another LAB_BRANCH only if you already have one with this name.

~~~bash
export GITHUB_USER=YOUR_GITHUB_USERNAME
export LAB_BRANCH=fcaj-cloud-save-lab
export LAB_REV=8ec0b60d756dd59b5bccf836af62536d9d41bc98

git clone "https://github.com/$GITHUB_USER/scam-maze-v2.git"
cd scam-maze-v2
git remote add upstream https://github.com/teehihi/scam-maze-v2.git
git fetch upstream main
git switch -c "$LAB_BRANCH" "$LAB_REV"
git push -u origin "$LAB_BRANCH"
git rev-parse HEAD
~~~

**Expected:** HEAD equals **8ec0b60d756dd59b5bccf836af62536d9d41bc98** and the branch appears in your fork. Use your established GitHub authentication for the push; do not push to upstream.

## 2. Run the existing checks

~~~bash
pnpm install --frozen-lockfile
node --test infrastructure/fcaj-cloud-save/api.test.mjs
pnpm --filter @scammaze/game typecheck
~~~

**Expected:** all six mock contract tests and typecheck pass. These checks do not authenticate to live Cognito or prove browser restore. At repository root, **pnpm dev** starts the landing project; to open the game as a guest run **pnpm --filter @scammaze/game dev** and visit **http://localhost:5174/**. The cloud button is absent by design without VITE_ values.

## 3. Know what backup includes

A V3 checkpoint holds a content version, up to 1,000 accepted actions and a valid position/view angle if present. Cloud Save accepts a compatible V3 checkpoint up to **50 KiB**, one slot per account; actions can include text entered into the in-game thesis. Guests still save to localStorage. Cloud uploads are off by default. This lab tests manual backup; players can also explicitly enable autosave for a sign-in session.

Continue to [the Vercel guest build](../5.5-local-development/).
