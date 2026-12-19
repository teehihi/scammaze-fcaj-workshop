---
title: "Deploy the Vercel guest build"
weight: 5
chapter: false
pre: " <b> 5.5. </b> "
---

## 1. Deploy the game package first

1. [Vercel Dashboard](https://vercel.com/dashboard) → **Add New… → Project → Import Git Repository**. If your fork is not listed, adjust the GitHub App permissions to include it. Choose your **scam-maze-v2 fork → Import**.
2. In **Configure Project** choose a distinct project name. Select **Framework Preset: Vite**, **Root Directory → Edit → apps/game → Continue**, **Build Command: pnpm run build**, and **Output Directory: dist**. Use the workspace pnpm install, with no cloud environment variables yet.
3. Choose **Deploy** to create the project. The first deployment may initially use the repository main branch. Do not claim the first build used the pinned lab branch without checking.
4. Project **Settings → Build and Deployment**: allow including source files outside Root Directory to resolve pnpm workspace packages; select **Node.js Version: 24.x** if available. **Settings → Environments → Production → Branch Tracking**: select your **fcaj-cloud-save-lab** branch. The existing team demo tracks main.
5. **Deployments → Create Deployment**: supply **fcaj-cloud-save-lab** as the Git Reference. If the button is unavailable, from your lab branch trigger the Git integration:

~~~bash
git commit --allow-empty -m "Build the workshop guest baseline on Vercel"
git push
git diff --exit-code "$LAB_REV" HEAD
~~~

The optional empty commit only triggers the build; the final command prints no changes from the pinned source.

## 2. Record the stable HTTPS origin

1. In **Deployments** wait for **Ready** and confirm **Production**. Check **Source** is your lab fork/branch. In **Settings → Domains**, choose the stable **project-name.vercel.app** URL, not the per-deployment preview URL.
2. On this domain expect the SCAMMAZE menu and **NEW GAME**, with no Cloud Save sign-in yet. Enter Chapter 1 once to confirm it is the game, not the landing page; otherwise check the root is **apps/game**.
3. In the same terminal, set the origin without a trailing slash, replacing the example with your actual Production domain:

~~~bash
export GAME_ORIGIN=https://YOUR_PROJECT.vercel.app
~~~

**Expected:** the guest game works on the exact origin used in the next [SAM deployment](../5.6-aws-preparation/). [Vercel Git deployments and production tracking](https://vercel.com/docs/git) · [Vercel monorepos](https://vercel.com/docs/monorepos/monorepo-faq).
