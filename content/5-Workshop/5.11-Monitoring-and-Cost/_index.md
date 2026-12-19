---
title: "Monitoring and cost"
weight: 11
chapter: false
pre: " <b> 5.11. </b> "
---

**CloudWatch → Logs → Log groups → /aws/lambda/scammaze-fcaj-cloud-save-save**: retention **7 days**. After an actual game request, open the latest log stream and check START/END/REPORT. In **Lambda → Monitor**, see Invocations, Errors, Duration once metrics arrive. Lambda Errors can be zero even when the API returned meaningful 4xx responses; use method/status columns or API metrics for those.

**Screenshot 11 — 11-cloudwatch-log-group.png:** log-group name and retention, not player identifiers. **Evidence pending.**


## Estimate cost and configure an alert

1. Estimate charges in the [AWS Pricing Calculator](https://calculator.aws/) for **Asia Pacific (Singapore)**. Example: 20 active test users, 1,000 GET + 1,000 PUT per month, 200 ms expected Lambda duration and 256 MB memory gives 2,000 API/Lambda requests and **100 GB-s**. For items up to ~51 KiB including metadata, up to **13,000 strong RRUs + 51,000 WRUs** in this example; add extra preliminary GETs/retries/deletes separately. Estimate Cognito MAU, CloudWatch 7-day logs, SAM S3 artifacts and non-AWS Vercel usage independently. Not a quote or measured billing; region, tier, and allowances may change the invoice.
2. **Billing and Cost Management → Budgets → Create budget → Use a template (simplified) → Monthly cost budget**. Name it, enter the budget approved for the sandbox and notification email you control, then **Create budget**. This is not a hard spending cap. If you lack billing access, ask the account owner.
