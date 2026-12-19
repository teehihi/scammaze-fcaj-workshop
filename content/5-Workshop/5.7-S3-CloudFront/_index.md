---
title: "Connect Vercel and local development"
weight: 7
chapter: false
pre: " <b> 5.7. </b> "
---

## 1. Map CloudFormation outputs

After [SAM deployment](../5.6-aws-preparation/), open **CloudFormation → Stacks → [STACK_NAME] → Outputs**.

| Vercel or local variable | Output | Format |
| --- | --- | --- |
| VITE_CLOUD_SAVE_API | CloudSaveApi | HTTPS execute-api origin; no /v1/save or /prod suffix. |
| VITE_COGNITO_DOMAIN | CognitoDomain | HTTPS Cognito hosted login domain, not the cognito-idp issuer. |
| VITE_COGNITO_CLIENT_ID | CognitoClientId | Public app client ID, not CognitoPool. |

Use HTTPS origins without trailing slashes. These are frontend settings, not passwords, AWS credentials, client secrets, or tokens.

## 2. Set variables and redeploy Production

1. Vercel → the **game project** from [5.5](../5.5-local-development/) → **Settings → Environment Variables → Add New** for each row. Scope all three to **Production**.
2. **Deployments → [the guest Production deployment from your lab branch] → … → Redeploy**. Changing variables cannot update an old bundle. Wait for **Ready**, verify the Source branch and open the stable Production HTTPS origin.
3. Expect **Sign in for cloud saves** in the bottom-right of the menu. If guest gameplay works but the control is missing, check the three values and whether the new Production deployment uses them.

{{< figure src="images/workshop/02-vercel-env.png" alt="Production environment variables; values are hidden." caption="Production environment variables; values are hidden." >}}

{{< figure src="images/workshop/01-vercel-ready.png" alt="Vercel: the Production deployment from main is Ready." caption="Vercel: the Production deployment from main is Ready." >}}

## 3. Optionally configure localhost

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
