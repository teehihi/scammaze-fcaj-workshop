---
title: "Deploy AWS with SAM"
weight: 6
chapter: false
pre: " <b> 5.6. </b> "
---

**Existing group demo:** skip deployment, inspect the existing stack in step 4. **Your own sandbox:** reserve a stable Vercel HTTPS hostname first; step 07 can deploy an unconfigured guest build to obtain one, and you then return to set the variables. Do not use a different per-commit preview URL for every Cognito callback.

1. Clone V2, not the Kiroween submission. Build the server package and validate SAM:

~~~bash
git clone https://github.com/teehihi/scam-maze-v2.git
cd scam-maze-v2
git checkout 22aa9c4704e0f10342625c026e5370388b1cf7f0
node --test infrastructure/fcaj-cloud-save/api.test.mjs
sh infrastructure/fcaj-cloud-save/build.sh
sam validate --lint --template-file infrastructure/fcaj-cloud-save/template.json --region ap-southeast-1
~~~

2. Substitute your unique lowercase Cognito domain prefix and stable HTTPS hostname before running. Origin parameters have **no trailing slash**. Use only your permitted sandbox session. SAM uploads an application package to S3; that bucket does not hold player progress.

~~~bash
sam deploy \
  --template-file infrastructure/fcaj-cloud-save/template.json \
  --region ap-southeast-1 \
  --stack-name scammaze-fcaj-cloud-save \
  --resolve-s3 --capabilities CAPABILITY_IAM \
  --parameter-overrides \
    LoginPrefix=YOUR_UNIQUE_LOGIN_PREFIX \
    GameOrigin=http://localhost:5174 \
    AdditionalGameOrigin=https://YOUR_STABLE_VERCEL_HOST
~~~

If your sandbox is approved for self-registration, append **AllowPublicSignUp=true** to the values after **--parameter-overrides**. Omit it to keep the default **false**, with test users created by an administrator.

3. If the sandbox requires a named profile, select it for both tools (for example with AWS_PROFILE). Stop on failed validation or unexpected IAM/account permissions. Do not create each stack component by hand if using SAM.
4. Console global **Search → CloudFormation → Stacks → scammaze-fcaj-cloud-save**. In **Stack info**, expect **CREATE_COMPLETE** on creation or **UPDATE_COMPLETE** on update. If you see **ROLLBACK_***, open **Events** and start with the first **CREATE_FAILED** or **UPDATE_FAILED** for a resource. In **Resources**, click a resource's **Physical ID** to open the exact resource in the correct region.
5. Open **Outputs**. Record **CloudSaveApi**, **CognitoDomain** and **CognitoClientId** for step 07. **CognitoPool** identifies the user pool and **SaveTable** identifies DynamoDB. The three client configuration values are not credentials.

**Expected:** successful stack status and all five outputs.

[AWS SAM deployment](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html) · [View CloudFormation stack information](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-view-stack-data-resources.html).
