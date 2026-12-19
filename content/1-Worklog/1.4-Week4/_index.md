---
title: "Week 4 Worklog"
weight: 4
chapter: false
pre: " <b> 1.4. </b> "
---

**Date range:** 19–25 October 2026

## Weekly objectives

- Develop a functional serverless REST API using Amazon API Gateway, AWS Lambda, and Amazon DynamoDB.
- Understand serverless application development workflows, including API design, request validation, error handling, and database integration.
- Apply AWS IAM least-privilege principles to Lambda execution roles and resource access permissions.
- Deploy and test serverless resources using AWS Management Console and explore Infrastructure as Code with AWS SAM or AWS CloudFormation.
- Implement application monitoring using Amazon CloudWatch Logs, Metrics, and Alarms, with Amazon SNS for notification delivery.
- Perform practical troubleshooting by simulating application errors and analyzing logs, metrics, and HTTP responses.
- Evaluate the architecture against AWS Well-Architected principles, focusing on Security, Operational Excellence, Reliability, and Cost Optimization.
- Refine the individual FCAJ Workshop Proposal by defining its use case, technical requirements, architecture, implementation scope, and validation plan.

## Daily worklog

{{< worklog-table >}}

{{< worklog-entry day="Day 1" date="19 October 2026" >}}

- Review Week 3 architecture; define a serverless REST API use case, endpoints, request/response formats, and DynamoDB data model.

**References**  [Amazon API Gateway - HTTP API with DynamoDB](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-dynamo-db.html) · [Amazon DynamoDB - Data modeling](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-modeling-nosql.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 2" date="20 October 2026" >}}

- Implement API Gateway, Lambda, and DynamoDB integration; test CRUD operations and handle invalid inputs, missing records, and application errors.

**References**  [Tutorial: Build an HTTP API with API Gateway and Lambda](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway-tutorial.html) · [API Gateway-  HTTP API with DynamoDB](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-dynamo-db.html)

Blog 1 on Amazon CloudWatch was published on the same day. [Blog 1](../../3-blogsposted/3.1-blog1/)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 3" date="21 October 2026" >}}

- Configure IAM execution roles and least-privilege permissions; explore AWS SAM or CloudFormation to define and deploy infrastructure reproducibly.

**References**  [Lambda execution roles](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html) · [AWS SAM Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html) · [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 4" date="22 October 2026" >}}

- Configure CloudWatch monitoring and SNS alerts; simulate failures, inspect logs and metrics, and document troubleshooting steps.

**References**  [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/) · [Monitoring Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-monitoring.html) · [Using CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html) · [Using SNS with CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 5" date="23 October 2026" >}}

- Test the end-to-end application; review security, reliability, and cost; update the architecture diagram and FCAJ Workshop Proposal.

**References**  [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/) · [FCAJ Regulations](https://hcm-rules.awsfcaj.com/) · [FCAJ Workshop Template](https://github.com/thienluhoan/fcj-workshop-template) · [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS Lambda best practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Weekly outcomes

- Serverless Application Development: Developed a practical understanding of building serverless REST APIs using Amazon API Gateway, AWS Lambda, and Amazon DynamoDB.
- API Implementation and Testing: Practiced implementing CRUD operations, validating API requests, handling missing records, and troubleshooting application errors.
- Security and Infrastructure Management: Strengthened understanding of IAM execution roles and least-privilege permissions; explored AWS SAM or AWS CloudFormation for reproducible infrastructure deployment.
- Monitoring and Troubleshooting: Learned to use Amazon CloudWatch Logs, Metrics, and Alarms to monitor application behavior and investigate failures; explored Amazon SNS for alert notifications.
- Architecture and Workshop Preparation: Reviewed the application against AWS Well-Architected principles and refined the FCAJ Workshop Proposal, including the architecture diagram, testing approach, and cost considerations.

## Journal figures

These figures come from my internship journal. Some screenshots hide account and resource identifiers.

{{< figure src="images/blog-1/publication.png" alt="Blog 1 as published in AWS Study Group VN." caption="Figure 2.11. Blog 1 as published in AWS Study Group VN." >}}

{{< figure src="images/worklog/figure-2-12.webp" alt="Creating the Week4Tasks table in Amazon DynamoDB." caption="Figure 2.12. Creating the Week4Tasks table in Amazon DynamoDB." >}}

{{< figure src="images/worklog/figure-2-13.webp" alt="Testing an AWS Lambda function and checking its DynamoDB response." caption="Figure 2.13. Testing an AWS Lambda function and checking its DynamoDB response." >}}

{{< figure src="images/worklog/figure-2-14.webp" alt="Configuring a least-privilege IAM execution policy for the DynamoDB lab." caption="Figure 2.14. Configuring a least-privilege IAM execution policy for the DynamoDB lab." >}}

{{< figure src="images/worklog/figure-2-15.webp" alt="Reviewing Lambda log events in Amazon CloudWatch." caption="Figure 2.15. Reviewing Lambda log events in Amazon CloudWatch." >}}

{{< figure src="images/worklog/figure-2-16.webp" alt="Monitoring Lambda metrics in Amazon CloudWatch." caption="Figure 2.16. Monitoring Lambda metrics in Amazon CloudWatch." >}}

{{< figure src="images/worklog/figure-2-08.webp" alt="CloudWatch architecture illustration reused in the journal’s Task Manager lab section." caption="Figure 2.17. CloudWatch architecture illustration reused in the journal’s Task Manager lab section." >}}

## Source records

Daily Worklog and the internship journal.

The AWS activities this week describe practice labs. The SCAMMAZE deployment lab remains **PLANNED**.
