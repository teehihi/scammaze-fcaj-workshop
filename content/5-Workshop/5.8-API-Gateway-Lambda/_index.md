---
title: "Validate API Gateway and Lambda"
weight: 8
chapter: false
pre: " <b> 5.8. </b> "
---

## 1. Verify the HTTP API in the console

1. **CloudFormation → Stacks → [STACK_NAME] → Resources → ProgressApi**, open the Physical ID; alternately use **API Gateway → APIs** and match the endpoint to CloudSaveApi.
2. **Routes**: select GET, PUT and DELETE on **/v1/save**. Each integrates with the same Lambda. **Stages** must include **$default**, not a /prod URL suffix.
3. **Authorization → Attach authorizers to routes**: expected authorizer **CognitoUser**, scope **scammaze-save/progress**. In **Manage authorizers** check Identity source **$request.header.Authorization**, issuer **https://cognito-idp.ap-southeast-1.amazonaws.com/[CognitoPool]**, and audience **CognitoClientId**. The issuer and the Cognito sign-in domain are different.
4. **CORS**: allowed origins localhost:5174 and the configured Production HTTPS origin, without a trailing slash or wildcard. Allowed methods DELETE, GET, OPTIONS, PUT. Allowed headers authorization, content-type. CORS does not replace JWT.

{{< figure src="images/workshop/07-api-routes.png" alt="GET, PUT and DELETE on /v1/save." caption="GET, PUT and DELETE on /v1/save." >}}

{{< figure src="images/workshop/08-api-jwt.png" alt="All three routes show JWT authorization. The GET detail shows the scammaze-save/progress scope." caption="All three routes show JWT authorization. The GET detail shows the scammaze-save/progress scope." >}}

{{< figure src="images/workshop/09-api-cors.png" alt="CORS allows localhost:5174 and the exact Production game domain." caption="CORS allows localhost:5174 and the exact Production game domain." >}}

## 2. Run the HTTP checks without a real access token

Use the existing AWS_REGION and STACK_NAME. The output and allowed Production origin are read from CloudFormation, not pasted from the browser.

~~~bash
export API_URL="$(aws cloudformation describe-stacks \
  --stack-name "$STACK_NAME" --region "$AWS_REGION" \
  --query "Stacks[0].Outputs[?OutputKey=='CloudSaveApi'].OutputValue | [0]" --output text)"
export GAME_ORIGIN="$(aws cloudformation describe-stacks \
  --stack-name "$STACK_NAME" --region "$AWS_REGION" \
  --query "Stacks[0].Parameters[?ParameterKey=='AdditionalGameOrigin'].ParameterValue | [0]" --output text)"

printf 'GET without token: '
curl -sS -o /dev/null -w '%{http_code}\n' "$API_URL/v1/save"
printf 'GET with a deliberately invalid token: '
curl -sS -o /dev/null -w '%{http_code}\n' \
  -H 'Authorization: Bearer invalid-workshop-test-token' "$API_URL/v1/save"

for ORIGIN in http://localhost:5174 "$GAME_ORIGIN" https://blocked.example.invalid; do
  printf '\nOrigin: %s\n' "$ORIGIN"
  curl -sS -D - -o /dev/null -X OPTIONS "$API_URL/v1/save" \
    -H "Origin: $ORIGIN" \
    -H 'Access-Control-Request-Method: PUT' \
    -H 'Access-Control-Request-Headers: authorization,content-type' \
    | awk 'NR==1 || tolower($0) ~ /^access-control-allow-(origin|methods|headers):/'
done
~~~

If you intentionally deployed without AdditionalGameOrigin, remove the empty Production entry from the origin loop. If API_URL is None, stop and check the AWS region, stack name, credentials and outputs.

| Request | Expected |
| --- | --- |
| GET without a token or with the invalid placeholder | Both **401 Unauthorized**. |
| OPTIONS from localhost:5174 | **204** with Access-Control-Allow-Origin for localhost:5174. |
| OPTIONS from the configured Production origin | **204** with Access-Control-Allow-Origin matching the exact HTTPS origin. |
| OPTIONS from blocked.example.invalid | Even if AWS returns **204**, **no** Access-Control-Allow-Origin is present, so a browser denies that origin's web access. |

The 401 tests verify invalid requests are rejected. Test legitimate access by signing into the game in [5.12](../5.12-testing/), not by copying an actual access token into commands or notes.

## 3. Verify Lambda

**CloudFormation → Resources → Handler → Physical ID** opens **[STACK_NAME]-save**. **Code → Runtime settings**: Node.js 22.x and index.handler. **Configuration → General configuration**: 256 MB, 10 s. **Configuration → Environment variables**: TABLE_NAME equals SaveTable. **Configuration → Permissions → Execution role**: GetItem/PutItem/DeleteItem only on the save table plus scoped logs. A direct Lambda console test does not prove API authorization.

~~~bash
aws lambda get-function-configuration \
  --function-name "$STACK_NAME-save" --region "$AWS_REGION" \
  --query '{Runtime:Runtime,Handler:Handler,MemoryMB:MemorySize,TimeoutSeconds:Timeout,Architecture:Architectures[0]}' \
  --output table
~~~

**Actual configuration:** nodejs22.x, index.handler, 256, 10, x86_64. Continue to [Cognito and test identities](../5.9-dynamodb-cognito/). [HTTP API JWT authorization](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) · [HTTP API CORS](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-cors.html).

{{< figure src="images/workshop/10-lambda-runtime.png" alt="Node.js 22.x runtime, index.handler and x86_64 architecture." caption="Node.js 22.x runtime, index.handler and x86_64 architecture." >}}

{{< figure src="images/workshop/11-lambda-config.png" alt="Lambda is configured with 256 MB of memory and a 10-second timeout." caption="Lambda is configured with 256 MB of memory and a 10-second timeout." >}}
