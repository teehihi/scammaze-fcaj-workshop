---
title: "Prepare the sandbox and tools"
weight: 2
chapter: false
pre: " <b> 5.2. </b> "
---

## 1. Accounts and tools

- Have GitHub and Vercel access; the Vercel Git integration must be authorized to read your own V2 fork.
- Use an approved AWS sandbox with CloudFormation/SAM, SAM staging S3, Cognito, API Gateway, Lambda, IAM execution role, DynamoDB and CloudWatch Logs permissions. Verify scope and budget with the sandbox owner first. Do not use production credentials or create a long-lived key in place of the provided session.
- Use a bash/zsh terminal and a WebGL2 browser. Install Git, curl, Node.js **24.x** (or **22.18+** for the test suite’s TypeScript loading), **pnpm 10.26.0**, AWS CLI v2 and AWS SAM CLI. The deployed Lambda runtime is Node.js 22, independent of the workstation runtime.

~~~bash
git --version
curl --version
node --version
pnpm --version
aws --version
sam --version
~~~

If pnpm differs, use the Node installation's Corepack or install the pinned version into your own Node environment with **npm install -g pnpm@10.26.0**. Recheck **pnpm --version**. Do not use npm instead of pnpm to install the workspace.

## 2. Verify the sandbox identity and region

1. [AWS Console](https://console.aws.amazon.com/) → account menu: select the approved sandbox. Region selector → **Asia Pacific (Singapore)**.
2. In the terminal, use the credential session provided for the lab. Set **AWS_PROFILE** to your own configured profile if needed, then use **aws sso login --profile your-profile** only for an Identity Center profile. If temporary credentials are already available in the shell, do not set an unrelated profile.

~~~bash
export AWS_REGION=ap-southeast-1
export AWS_DEFAULT_REGION="$AWS_REGION"
export AWS_PAGER=''
aws sts get-caller-identity --query Account --output text
~~~

**Expected:** the account matches the approved sandbox, and the check does not return ExpiredToken. Keep this terminal and continue to [the source checkout](../5.3-understanding-scammaze/). Use dummy game data; mask emails, account IDs and sign-in secrets in screenshots.
