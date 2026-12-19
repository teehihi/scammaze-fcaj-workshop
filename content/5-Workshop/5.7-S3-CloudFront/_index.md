---
title: "Deploy the game on Vercel"
weight: 7
chapter: false
pre: " <b> 5.7. </b> "
---

1. [Vercel Dashboard](https://vercel.com/dashboard) → **Add New… → Project → Import Git Repository**. Import **teehihi/scam-maze-v2** (or your V2 fork). Do not repoint the existing Kiroween landing project.
2. In **Configure Project** choose a new name, **Framework Preset = Vite**, **Root Directory → Edit → apps/game → Continue**. Expect build command **pnpm run build** for the game package, output **dist**. Under project **Settings → Build and Deployment** (or **General** on some layouts), check **Include source files outside of the Root Directory in the Build Step** for workspace packages. Confirm **Production Branch: main** under **Settings → Environments → Production** or **Settings → Git**. If you need a hostname first, deploy guest mode once, run step 02, then return here.
3. Open V2 game **Settings → Environment Variables → Add New**, choose **Production** for each row:

| Frontend variable | CloudFormation output |
| --- | --- |
| VITE_CLOUD_SAVE_API | CloudSaveApi: HTTPS execute-api base URL, without /v1/save |
| VITE_COGNITO_DOMAIN | CognitoDomain: HTTPS hosted Cognito domain |
| VITE_COGNITO_CLIENT_ID | CognitoClientId: app client ID, not the user pool ID |

Do not put any secret or token into a Vite variable. Use URL origins without a trailing slash. A change only takes effect in a new build.

4. **Deployments → [main Production deployment] → … → Redeploy**, confirm Production, and wait for **Ready**. Verify repo, branch, deployed SHA and the stable hostname; this project's deployment is different from Vercel's landing page.
5. Open the production hostname and verify **Sign in for cloud saves**. If a new hostname is used, update the SAM origin parameter so **both** Cognito callback/logout and API CORS remain exact. If the button is absent but guest play works, validate the three variables, Production scope and new deployment before changing security settings.

**Screenshot 12 — 12-vercel-repo-root.png:** intended V2 repository and apps/game. **Evidence pending.**

**Screenshot 13 — 13-vercel-env-names.png:** variable names and scope only; hide values. **Evidence pending.**

**Screenshot 14 — 14-vercel-production-deploy.png:** Ready/Production and source SHA. **Evidence pending.**

[Vercel Git integration](https://vercel.com/docs/git) · [Monorepo root settings](https://vercel.com/docs/monorepos/monorepo-faq) · [Environment variables](https://vercel.com/docs/environment-variables).
