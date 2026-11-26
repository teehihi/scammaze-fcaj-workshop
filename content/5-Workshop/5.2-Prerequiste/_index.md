---
title: "Prerequisites"
weight: 2
chapter: false
pre: " <b> 5.2. </b> "
---

## Local frontend

| Tool | Requirement |
| --- | --- |
| Git | Clone and check out the documented source revision. Git LFS stores authoring source models under `apps/game/assets-src`. Use normal LFS checkout if working with those files. |
| Node.js | The root manifest requires `>=22.12.0`. |
| pnpm | The root manifest pins `10.26.0`. |
| Browser | Use a desktop browser with WebGL, JavaScript, local storage and a keyboard and mouse for the game. |

Run `git --version`, `node --version` and `pnpm --version` before installing. Use the locked dependency graph and a writeable workspace with space for 3D assets and the pnpm store. See the [workspace manifest](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/package.json) and [Git LFS rules](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/.gitattributes).

## Future AWS lab

**PLANNED.** Obtain an approved sandbox AWS account, an assigned deployment role, AWS CLI v2, and AWS SAM CLI. Record the real CLI versions with `aws --version` and `sam --version` when the lab runs. Verify the selected profile and account with `aws sts get-caller-identity --profile <lab-profile>` before changes. Confirm the service region, quotas, and permissions for the SAM stack, static delivery, identity, data, monitoring, and budget alerts. The cost baseline uses Singapore. Follow the [AWS CLI install guide](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) and [SAM CLI install guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html).
