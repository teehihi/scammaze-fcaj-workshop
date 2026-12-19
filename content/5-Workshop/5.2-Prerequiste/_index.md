---
title: "Prepare the sandbox and tools"
weight: 2
chapter: false
pre: " <b> 5.2. </b> "
---

1. Sign into the [AWS Management Console](https://console.aws.amazon.com/) using the session provided for the workshop. Open the top-right account menu and verify this is the sandbox, not a production or personal account. Ask the sandbox administrator if you cannot create IAM roles or do not know the budget.
2. In the top bar, open the **Region selector → Asia Pacific (Singapore)**. Check **ap-southeast-1** on every AWS console screen. Vercel does not need to use the same region.
3. Open a terminal on the lab machine:

~~~bash
aws --version
sam --version
node --version    # Tests were run using Node 24
pnpm --version
aws sts get-caller-identity --query Arn --output text
~~~

**Expected:** CLI/SAM/Node/pnpm are present and STS shows the intended sandbox session. An expired or invalid token means reauthenticate through the lab's access method. Do not create a long-lived key simply to get unstuck.

**Screenshot 01 — 01-aws-region.png:** region selector with Singapore; hide account identity. **Evidence pending.**
