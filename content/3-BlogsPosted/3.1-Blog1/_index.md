---
title: "Amazon CloudWatch: How Can You Tell When a Serverless Application Is Failing?"
weight: 1
chapter: false
pre: " <b> 3.1. </b> "
menuTitle: "Blog 1"
---

**Status** Published in Vietnamese in AWS Study Group VN on **20 October 2026**. This page summarizes the original article in English. [Original Facebook post](https://www.facebook.com/photo?fbid=2559514877847641&set=gm.2310918799673079&idorvanity=660548818043427)

## The monitoring problem

An application can deploy successfully and later start returning errors or taking longer to respond. Amazon CloudWatch collects signals that let operators investigate these changes without watching the AWS Console throughout the day.

- **Logs** record what happened during an invocation and give operators context when investigating a failure.
- **Metrics** track changes in measures such as Lambda `Invocations`, `Errors` and `Duration`.
- **Alarms** evaluate a metric over configured periods and can send a notification when the alarm changes state.
- **Dashboards** show several signals together so operators can compare error counts, request volume and duration.

## Example architecture

In the article’s example, Cognito issues tokens to a signed-in client. An API Gateway HTTP API checks the token and route scope before invoking Lambda. Lambda uses an IAM execution role to read or write the required DynamoDB data and send application logs to CloudWatch Logs. The example uses seven days of log retention.

Lambda publishes invocation metrics separately from application logs. A CloudWatch alarm evaluates the `Errors` metric and can publish to an SNS topic when it enters `ALARM`. A confirmed subscriber receives the email. AWS Budgets has its own notification path for spending.

{{< figure src="images/blog-1/cloudwatch-architecture.png" alt="CloudWatch example showing a signed-in client calling API Gateway and Lambda, with Lambda metrics evaluated by an alarm that notifies Amazon SNS" caption="Monitoring and alerting example from the blog." >}}

## Diagnosing a failure

If an invocation throws an unhandled exception, check the Lambda errors and inspect the matching logs. An HTTP 4xx or 5xx can also originate at API Gateway or be an application response returned by a successfully invoked Lambda. Compare API-level status metrics with Lambda metrics before deciding where to investigate.

Use scoped IAM roles, avoid credentials and tokens in logs, choose a retention period, and tune the alarm threshold to the expected traffic. Track the costs of ingestion, retention and alerting. This diagram illustrates a sample API, not the deployed SCAMMAZE system. The [workshop monitoring chapter](../../5-workshop/5.11-monitoring-and-cost/) separates the metrics collected from the alarm configuration exercise.

## Publication evidence

{{< figure src="images/blog-1/publication.png" alt="Screenshot of the Vietnamese CloudWatch article in AWS Study Group VN with its October 20 posting date" caption="Facebook post captured in the internship journal, figure 2.11." >}}

## References

- [Amazon CloudWatch overview](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)
- [Lambda metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html)
- [CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html)
- [API Gateway HTTP API JWT authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html)
