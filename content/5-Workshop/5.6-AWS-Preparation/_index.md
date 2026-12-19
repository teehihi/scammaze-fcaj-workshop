---
title: "Deploy the AWS stack with SAM"
weight: 6
chapter: false
pre: " <b> 5.6. </b> "
---

Use the game checkout and shell from [the Vercel deployment](../5.5-local-development/). When inspecting the existing group demo, skip deploying and inspect **scammaze-fcaj-cloud-save** in CloudFormation.

## Step 1. Set the stack parameters

- **LOGIN_PREFIX:** use a unique Cognito domain prefix with lowercase letters, digits and hyphens. Start and end with a letter or digit.
- **PUBLIC_SIGNUP:** keep `false` for an admin-managed sandbox. Use `true` only if email-verified public registration is allowed.
- **STACK_NAME:** choose your own lab stack name, not the team demo.
- **GAME_ORIGIN:** keep the Production HTTPS origin from 5.5, without a trailing slash.
- **AWS_REGION:** use `ap-southeast-1`, as prepared in 5.2.

Replace the example values with your own sandbox settings and run:

~~~bash
export STACK_NAME=scammaze-cloud-save-lab
export LOGIN_PREFIX=YOUR_UNIQUE_LOWERCASE_PREFIX
export PUBLIC_SIGNUP=false
~~~

## Step 2. Test and package the Lambda function

~~~bash
node --test infrastructure/fcaj-cloud-save/api.test.mjs
sh infrastructure/fcaj-cloud-save/build.sh
test -s infrastructure/fcaj-cloud-save/.build/index.js
sam validate --lint --template-file infrastructure/fcaj-cloud-save/template.json --region "$AWS_REGION"
~~~

**Expected:** a non-empty index.js bundle and SAM validates the template. The build runs esbuild 0.25.12 targeting the Lambda Node.js 22 runtime.

## Step 3. Deploy the stack

~~~bash
sam deploy \
  --template-file infrastructure/fcaj-cloud-save/template.json \
  --region "$AWS_REGION" \
  --stack-name "$STACK_NAME" \
  --resolve-s3 \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides \
    "LoginPrefix=$LOGIN_PREFIX" \
    "GameOrigin=http://localhost:5174" \
    "AdditionalGameOrigin=$GAME_ORIGIN" \
    "AllowPublicSignUp=$PUBLIC_SIGNUP"
~~~

**--resolve-s3** uses or creates the SAM staging bucket for the function artifact, not game hosting or save storage. **CAPABILITY_IAM** allows the template to create the Lambda execution role. If the domain prefix is already in use, choose a different prefix for your own stack. Do not configure one callback manually where CloudFormation manages both Cognito and CORS.

## Step 4. Verify the stack and collect its outputs

1. **CloudFormation → Stacks → [STACK_NAME] → Stack info**: expect **CREATE_COMPLETE** for a fresh stack or **UPDATE_COMPLETE** for an update. On rollback, open **Events** and read the first failed resource.
2. **Resources**: open Physical IDs to find the exact Cognito, Lambda, HTTP API, DynamoDB and log group for the selected stack.
3. **Outputs**: verify **CloudSaveApi**, **CognitoDomain**, **CognitoClientId**, **CognitoPool**, **SaveTable**:

~~~bash
aws cloudformation describe-stacks --stack-name "$STACK_NAME" \
  --region "$AWS_REGION" \
  --query 'Stacks[0].Outputs[*].[OutputKey,OutputValue]' --output table
~~~

{{< figure src="images/workshop/03-stack-status.png" alt="The Singapore CloudFormation stack is in UPDATE_COMPLETE." caption="The Singapore CloudFormation stack is in UPDATE_COMPLETE." >}}

{{< figure src="images/workshop/04-stack-outputs.png" alt="Five stack outputs. Use the values from your own stack when reproducing the lab." caption="Five stack outputs. Use the values from your own stack when reproducing the lab." >}}

Continue to [connect the frontend](../5.7-s3-cloudfront/). [AWS SAM deployment](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html) · [AWS CloudFormation stack information](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-view-stack-data-resources.html).
