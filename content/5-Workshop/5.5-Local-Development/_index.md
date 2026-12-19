---
title: "Deploy SCAMMAZE to Vercel"
weight: 5
chapter: false
pre: " <b> 5.5. </b> "
---

Deploy the game to get the HTTPS origin that Cognito and API Gateway will use. The game runs in guest mode for now. Cloud Save is connected later.

## Step 1. Import the GitHub repository

1. Sign in to the [Vercel Dashboard](https://vercel.com/dashboard).
2. Select **Add New… → Project**.
3. Under **Import Git Repository**, find **YOUR_GITHUB_USERNAME/scam-maze-v2** and select **Import**. If the fork is missing, open **Adjust GitHub App Permissions** and allow Vercel to read it.

## Step 2. Configure the game build

Enter these settings under **Configure Project**:

| Vercel field | Value |
| --- | --- |
| Project Name | Your own name, such as `scammaze-cloud-save-lab-yourname` |
| Framework Preset | **Vite** |
| Root Directory | Select **Edit → apps/game → Continue** |
| Build Command | `pnpm run build` |
| Output Directory | `dist` |
| Install Command | Leave the default so Vercel uses `pnpm-lock.yaml` |
| Environment Variables | Do not add Cloud Save variables yet |

Select **Deploy** to create the project. The first build may use the fork's default branch. Set the lab branch in the next step before verifying the deployment.

## Step 3. Set the Production branch and deploy

1. Under **Settings → Build and Deployment**, confirm **Root Directory** is **apps/game** and enable **Include source files outside of the Root Directory in the Build Step** so the workspace packages are available. Select **Node.js Version: 24.x** if offered.
2. Go to **Settings → Environments → Production → Branch Tracking** and select the branch pushed in section 5.3 (`LAB_BRANCH`, **fcaj-cloud-save-lab** by default). The team demo tracks **main**.
3. Open **Deployments**, select **…** in the page header, and choose **Create Deployment**. Enter your `LAB_BRANCH` as the **Git Reference** and confirm.

If **Create Deployment** is unavailable, run these commands from the lab branch. The empty commit leaves the source unchanged. The final command compares the contents with the pinned revision. If Vercel skips a build with no changed files, use **Create Deployment** to select the branch or commit directly.

~~~bash
git commit --allow-empty -m "Build the workshop guest baseline on Vercel"
git push
git diff --exit-code "$LAB_REV" HEAD
~~~

## Step 4. Open the game and record its HTTPS origin

1. In **Deployments**, open the **Production** deployment marked **Ready**. Check **Source** points to your fork and the selected `LAB_BRANCH`.
2. Under **Settings → Domains**, open the stable project domain, for example **project-name.vercel.app**. Do not use a per-deployment Preview URL.
3. Select **NEW GAME** and confirm you can enter Chapter 1. Cloud Save sign-in should not appear yet. If you see the landing page rather than the game menu, recheck **Root Directory = apps/game**.
4. In the same terminal, set `GAME_ORIGIN` to your Production origin without a trailing slash.

~~~bash
export GAME_ORIGIN=https://YOUR_PROJECT.vercel.app
~~~

**Expected result:** The game runs in guest mode at the Production origin. Keep the terminal open to use `GAME_ORIGIN` in [the SAM deployment](../5.6-aws-preparation/).

[Vercel Git deployments and production tracking](https://vercel.com/docs/git) · [Vercel monorepos](https://vercel.com/docs/monorepos/monorepo-faq).
