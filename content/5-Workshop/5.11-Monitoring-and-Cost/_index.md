---
title: "Monitoring and costs"
weight: 11
chapter: false
pre: " <b> 5.11. </b> "
---

## 1. Observe the stack without provisioning monitoring resources

After a game request open **CloudWatch → Logs → Log groups → /aws/lambda/[STACK_NAME]-save**, confirm **7 days** retention and review START/END/REPORT in the latest stream. In **Lambda → Functions → [STACK_NAME]-save → Monitor**, look at Invocations, Errors and Duration. In **API Gateway → APIs → [HTTP API] → Monitor**, or **CloudWatch → Metrics → All metrics → API Gateway**, choose the API and stage for Count, 4xx and 5xx. Metrics may lag. A new account's GET 404 is expected; Lambda Errors = 0 does not mean all HTTP replies are 2xx.

**Optional sandbox extension, not deployed for the shared demo:** **CloudWatch → Alarms → All alarms → Create alarm → Select metric**; choose the HTTP API **5xx** series for **$default**. Set Sum, 5 minutes, threshold ≥ 1, one of one datapoints, and missing data not breaching. Select an existing SNS topic only if approved, or configure no action. [AWS HTTP API metrics](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-metrics.html).

{{< figure src="images/workshop/13-cloudwatch-log.png" alt="The save function’s log group has one-week retention." caption="The save function’s log group has one-week retention." >}}

## 2. Estimate one month in Singapore

Assume 20 users, each making **25 manual backups and 25 cloud resumes**. A backup includes GET revision and PUT; a resume is one GET. That gives 1,000 GET and 500 PUT plus up to 1,500 CORS OPTIONS; OPTIONS does not invoke Lambda. Use a 21 KiB item including metadata: six strongly consistent read units and 21 write units. Assume Lambda 0.2 seconds average and 0.25 GB memory rather than claiming measured speed.

| Service | Quantity × Singapore unit rate | USD/month |
| --- | --- | ---: |
| HTTP API | 3,000 requests × $1.25/million | 0.00375 |
| Lambda x86 | 1,500 × $0.20/million + 75 GB-s × $0.0000166667 | 0.00155 |
| DynamoDB Standard on-demand | 6,000 RRU × $0.1425/million + 10,500 WRU × $0.71/million + 0.001 GB-mo × $0.285 | 0.00860 |
| CloudWatch Logs | 0.01 GB ingestion × $0.70 + 0.003 GB-mo storage × $0.03 | 0.00709 |
| SAM staging S3 Standard | 0.02 GB-mo × $0.025 + 50 PUT × $0.005/1,000 + 100 GET × $0.0004/1,000 | 0.00079 |
| Cognito Lite | 20 direct MAU within the published 10,000 MAU allowance, if eligible | 0.00000 |
| **Modeled total** | **Before other free tiers or credits** | **≈ 0.0218** |

Prices checked on **19 December 2026** from AWS regional files for [HTTP API](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonApiGateway/current/ap-southeast-1/index.json), [Lambda](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSLambda/current/ap-southeast-1/index.json), [DynamoDB](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonDynamoDB/current/ap-southeast-1/index.json), [CloudWatch](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonCloudWatch/current/ap-southeast-1/index.json), [S3](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/ap-southeast-1/index.json), and [Cognito pricing](https://aws.amazon.com/cognito/pricing/). This includes DynamoDB storage at its list rate before the included allowance. Excludes Vercel, taxes, internet transfer beyond the account-wide applicable allowance, optional alarms and undeployed components. This is a reproducible calculation, not an invoice or a price commitment.

The [saved AWS Pricing Calculator estimate](https://calculator.aws/#/estimate?id=0e0587cd334e3c2d6497d2ff1ce88f8f9cb22791) displays **USD 0.02/month** and **USD 0.24 for 12 months** for five Singapore line items: HTTP API, Lambda, DynamoDB, CloudWatch Logs and SAM artifact storage in S3. The Calculator rounds the displayed totals and uses its own storage assumptions. The detailed model above computes approximately USD 0.0218/month and lists the conditional Cognito Lite allowance separately; the saved estimate has no Cognito line item. Neither figure is measured AWS spending.

To repeat the estimate, [AWS Pricing Calculator](https://calculator.aws/) → **Create estimate → Add service** → select **Asia Pacific (Singapore)** and enter the listed workload, using HTTP API, on-demand DynamoDB, x86 Lambda and standard storage/log classes.

## 3. Optional billing alert

**Billing and Cost Management → Budgets → Create budget → Use a template (simplified) → Monthly cost budget**. Use an amount approved by the sandbox owner and an authorized notification address. A Budget warns about cost; it is **not a hard cap** and is not the application's 5xx alarm.

{{< figure src="images/workshop/14-aws-budget.png" alt="The demo environment’s AWS Budget is USD 1 per month." caption="The demo environment’s AWS Budget is USD 1 per month." >}}
