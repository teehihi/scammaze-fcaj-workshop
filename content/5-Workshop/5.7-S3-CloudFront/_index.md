---
title: "Connect Vercel and local development"
weight: 7
chapter: false
pre: " <b> 5.7. </b> "
---

## Step 1. Collect the three CloudFormation outputs

After [SAM deployment](../5.6-aws-preparation/), open **CloudFormation → Stacks → [STACK_NAME] → Outputs**.

| Vercel or local variable | Output | Format |
| --- | --- | --- |
| VITE_CLOUD_SAVE_API | CloudSaveApi | HTTPS execute-api origin; no /v1/save or /prod suffix. |
| VITE_COGNITO_DOMAIN | CognitoDomain | HTTPS Cognito hosted login domain, not the cognito-idp issuer. |
| VITE_COGNITO_CLIENT_ID | CognitoClientId | Public app client ID, not CognitoPool. |

Use HTTPS origins without trailing slashes. These are frontend settings, not passwords, AWS credentials, client secrets, or tokens.

## Step 2. Add the three Vercel variables

1. In the [Vercel Dashboard](https://vercel.com/dashboard), open the **game project** created in [section 5.5](../5.5-local-development/).
2. Go to **Settings → Environment Variables → Add New**. Enter **Name** from the first column of the table and **Value** from the matching CloudFormation output.
3. Select **Production** and save. Repeat until all three variables are listed.

{{< figure src="images/workshop/02-vercel-env.png" alt="Production environment variables; values are hidden." caption="Production environment variables; values are hidden." >}}

## Step 3. Redeploy and check for the sign-in control

1. In **Deployments**, open the **Production** deployment for the lab branch. Select **… → Redeploy** and confirm. Existing builds do not pick up newly added variables.
2. Wait for **Ready**, verify the branch under **Source**, and open the stable Production HTTPS domain.
3. Look for **Sign in for cloud saves** at the bottom-right of the menu. If the game loads but the control is missing, return to Step 2 and verify all three names, values, and the **Production** scope.

{{< figure src="images/workshop/01-vercel-ready.png" alt="Vercel: the Production deployment from main is Ready." caption="Vercel: the Production deployment from main is Ready." >}}

## Step 4 (optional). Run the game locally

From repository root with the same **STACK_NAME** and **AWS_REGION**, copy this block. It reads the outputs; it does not replace an existing .env.local.

~~~bash
cf_output() {
  aws cloudformation describe-stacks --stack-name "$STACK_NAME" \
    --region "$AWS_REGION" \
    --query "Stacks[0].Outputs[?OutputKey=='$1'].OutputValue | [0]" \
    --output text
}
export API_URL="$(cf_output CloudSaveApi)"
export COGNITO_ORIGIN="$(cf_output CognitoDomain)"
export COGNITO_CLIENT_ID="$(cf_output CognitoClientId)"

for value in "$API_URL" "$COGNITO_ORIGIN" "$COGNITO_CLIENT_ID"; do
  if [ -z "$value" ] || [ "$value" = "None" ]; then
    echo "Missing CloudFormation output: check AWS sandbox, region and stack." >&2
    break
  fi
done

if [ ! -e apps/game/.env.local ] \
   && [ -n "$API_URL" ] && [ "$API_URL" != None ] \
   && [ -n "$COGNITO_ORIGIN" ] && [ "$COGNITO_ORIGIN" != None ] \
   && [ -n "$COGNITO_CLIENT_ID" ] && [ "$COGNITO_CLIENT_ID" != None ]; then
  printf 'VITE_CLOUD_SAVE_API=%s\nVITE_COGNITO_DOMAIN=%s\nVITE_COGNITO_CLIENT_ID=%s\n' \
    "$API_URL" "$COGNITO_ORIGIN" "$COGNITO_CLIENT_ID" > apps/game/.env.local
fi
~~~

If the file already exists, update just the three named settings. Keep the file local and restart the dev server.

~~~bash
pnpm --filter @scammaze/game dev
~~~

**Expected:** **http://localhost:5174/**, with cloud sign-in after successful configuration. If port 5174 is in use, stop the other process. **127.0.0.1** is not the registered localhost hostname. For a second physical device use the stable Vercel HTTPS URL.

Continue to [API validation](../5.8-api-gateway-lambda/). [Vercel environment variables](https://vercel.com/docs/environment-variables).
