---
title: "Monitoring and Cost"
weight: 11
chapter: false
pre: " <b> 5.11. </b> "
---

{{% notice warning %}}
**PLANNED** — This lab describes the intended AWS implementation. Record observed results after deployment.
{{% /notice %}}


## CloudWatch plan

Record API request ID, route, status category, and elapsed time. Use API 4xx/5xx and latency, Lambda errors and throttles, and DynamoDB throttles or failed conditions to distinguish authentication, application and storage issues. For the demo, force a controlled validation error and verify the expected metric and redacted log. Establish an alarm for sustained server errors and record the notification test. Start with 7–14 days of logs and adjust based on evidence.

## FinOps plan

The Singapore baseline estimates **$28.68** over three months, including a $7.50 reserve. Recalculate from actual request counts and asset sizes, and itemize the $8.73 estimate for logs and metrics. Count CDN delivery and API transfer separately. Keep interactions local, cache immutable assets and batch optional milestone events. Set actual and forecast alerts in AWS Budgets and record receiving them. Track spend and credits separately because budget alerts can arrive after spending occurs.

- Estimate assumptions and service breakdown. [SCAMMAZE FinOps baseline](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/finops/COST_ESTIMATION.md)
- Operating references. [CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) and [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- [EVIDENCE REQUIRED: Calculator share link, alarm configuration and controlled test, sanitized billing comparison]
