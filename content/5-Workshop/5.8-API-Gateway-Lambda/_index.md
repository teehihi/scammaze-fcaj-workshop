---
title: "API Gateway and Lambda"
weight: 8
chapter: false
pre: " <b> 5.8. </b> "
---

1. **API Gateway → APIs → HTTP API whose endpoint matches CloudSaveApi** (or follow **ProgressApi** in CloudFormation Resources). Open **Routes**: **GET /v1/save**, **PUT /v1/save**, and **DELETE /v1/save** all integrate with the stack Lambda. The live stage is **$default**; do not add /prod to the endpoint.
2. Choose **Authorization → Attach authorizers to routes** and inspect each method. Verify its JWT authorizer and **Authorization scopes: scammaze-save/progress**. Under **Manage authorizers** verify that **Issuer** is the Cognito user-pool issuer (cognito-idp…) and **Audience** matches the app client ID. Do not relax auth to make a test pass.
3. Open **CORS**. **Allowed origins** include only the allowed localhost and stable HTTPS demo origins. Verify methods GET, PUT, DELETE, OPTIONS and headers authorization, content-type. No wildcard. CORS is a browser rule, not an authorization mechanism.
4. To check the unauthenticated route from your terminal, set API_URL to the CloudSaveApi output and run:

~~~bash
curl -s -o /dev/null -w '%{http_code}\n' "$API_URL/v1/save"
~~~

**Expected:** HTTP **401** without a token; if you get 403 or a different result, verify the endpoint, region, route, and permission settings before claiming success.

**Screenshot 06 — 06-api-gateway-routes.png:** three methods. **Evidence pending.**

**Screenshot 07 — 07-api-gateway-jwt-scope.png:** JWT authorizer and scope, no tokens. **Evidence pending.**

**Screenshot 08 — 08-api-gateway-cors.png:** origin allowlist, methods and headers. **Evidence pending.**

[AWS HTTP API JWT authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) · [HTTP API CORS](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-cors.html).

## Verify Lambda

**Lambda → Functions → scammaze-fcaj-cloud-save-save**. **Code → Runtime settings:** Node.js 22.x, index.handler. **Configuration → General configuration:** 256 MB, 10 seconds. **Configuration → Environment variables:** TABLE_NAME matches SaveTable. **Configuration → Permissions:** the execution role permits GetItem/PutItem/DeleteItem on this one table and writes to the function's log group. A Lambda console test with invented JWT claims is not proof of real API authorization.

**Screenshot 09 — 09-lambda-runtime.png:** runtime and handler. **Evidence pending.**
