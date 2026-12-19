---
title: "Week 5 Worklog"
weight: 5
chapter: false
pre: " <b> 1.5. </b> "
---

**Date range:** 26 October–1 November 2026

## Weekly objectives

- Gain hands-on experience in building an event-driven serverless application using Amazon S3, AWS Lambda, and Amazon CloudWatch.
- Implement an image processing workflow that automatically processes uploaded images and stores the resulting files in Amazon S3.
- Configure Amazon S3 event notifications to trigger AWS Lambda functions in response to object upload events.
- Apply AWS Identity and Access Management (IAM) best practices by configuring execution roles and granting least-privilege permissions.
- Perform functional testing and troubleshoot application failures using Amazon CloudWatch Logs and Metrics.
- Evaluate the solution's security, reliability, and cost considerations based on the AWS Well-Architected Framework.
- Document implementation findings, update the architecture diagram, and consolidate technical results for the FCAJ Workshop Proposal.
- Perform a complete cleanup of temporary AWS resources after testing and verify that unnecessary billable resources have been removed.

## Daily worklog

{{< worklog-table >}}

{{< worklog-entry day="Day 1" date="26 October 2026" >}}

- Set up the development environment and design a serverless image processing pipeline using Amazon S3, AWS Lambda, and Amazon CloudWatch. Define the processing workflow, identify the required AWS permissions, and prepare sample images and test cases.

**References**  [Amazon S3 Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) · [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 2" date="27 October 2026" >}}

- Implement an AWS Lambda function to process uploaded images. Create an Amazon S3 bucket, configure the required IAM execution role, and test image processing with sample files. Verify that processed images are stored and can be retrieved successfully.

**References**  [Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) · [AWS Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) · [AWS IAM Documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 3" date="28 October 2026" >}}

- Configure Amazon S3 event notifications to automatically invoke the Lambda function when a new image is uploaded. Test the event-driven workflow, verify processing results, and investigate potential issues such as duplicate invocations and recursive event triggers.

**References**  [Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html) · [AWS Lambda with Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 4" date="29 October 2026" >}}

- Test the serverless pipeline with valid and invalid image files. Monitor Lambda execution through Amazon CloudWatch Logs and Metrics, troubleshoot processing errors, and review IAM permissions, timeout settings, and failure-handling mechanisms. Record test results and verify the expected application behavior.

**References**  [Monitoring AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/lambda-monitoring.html) · [AWS Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html) · [AWS IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 5" date="30 October 2026" >}}

- Review the implementation results and evaluate security, reliability, and cost considerations based on the AWS Well-Architected Framework. Update the architecture diagram and technical documentation. Perform cleanup by deleting temporary S3 objects and buckets, removing test event configurations and Lambda functions, and deleting associated IAM roles and policies when no longer needed. Verify that temporary resources have been removed, review AWS billing information, and finalize the technical findings for the FCAJ Workshop Proposal.

**References**  [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS Pricing Calculator](https://calculator.aws/) · [Deleting an S3 Bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-bucket.html) · [AWS Lambda Function Management](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html)

{{< /worklog-entry >}}

{{< worklog-entry day="31 October 2026" date="FCAJ Community Day" >}}

Attended sessions on AWS learning resources, AI in development, multiplayer web games, Lambda, SQS and open source. [Event report](../../4-eventparticipated/4.2-event2/)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Weekly outcomes

- Serverless Application Development: Gained practical experience in designing and implementing an event-driven image processing pipeline using Amazon S3 and AWS Lambda.
- Event-Driven Architecture: Explored the integration between Amazon S3 event notifications and Lambda functions to automate image processing following object uploads.
- Application Security: Applied IAM least-privilege principles to manage Lambda execution permissions and access to S3 resources.
- Monitoring and Troubleshooting: Practiced using Amazon CloudWatch Logs and Metrics to inspect Lambda executions, identify processing failures, and evaluate application behavior.
- Reliability and Cost Optimization: Reviewed input validation, failure handling, resource usage, and AWS cost considerations to improve operational reliability.
- Resource Cleanup: Removed temporary lab resources after testing and reviewed the remaining AWS resources to reduce the risk of unnecessary charges.
- Workshop Proposal Development: Documented the architecture, implementation approach, testing strategy, cleanup procedure, and cost considerations to support further development of the FCAJ Workshop Proposal.

## Journal figures

These figures come from my internship journal. Some screenshots hide account and resource identifiers.

{{< figure src="images/worklog/figure-2-18.webp" alt="Serverless image processing architecture using Amazon S3, AWS Lambda and Amazon CloudWatch." caption="Figure 2.18. Serverless image processing architecture using Amazon S3, AWS Lambda and Amazon CloudWatch." >}}

{{< figure src="images/worklog/figure-2-19.webp" alt="Organizing the input and output folders in an Amazon S3 bucket." caption="Figure 2.19. Organizing the input and output folders in an Amazon S3 bucket." >}}

{{< figure src="images/worklog/figure-2-20.webp" alt="Configuring the IAM execution policy for access to the Amazon S3 lab bucket." caption="Figure 2.20. Configuring the IAM execution policy for access to the Amazon S3 lab bucket." >}}

{{< figure src="images/worklog/figure-2-21.webp" alt="Implementing and deploying the image-processing Lambda function." caption="Figure 2.21. Implementing and deploying the image-processing Lambda function." >}}

{{< figure src="images/worklog/figure-2-22.webp" alt="Configuring an S3 event notification to trigger the Lambda function on upload." caption="Figure 2.22. Configuring an S3 event notification to trigger the Lambda function on upload." >}}

{{< figure src="images/worklog/figure-2-23.webp" alt="Checking that the JSON output from an image upload is stored in Amazon S3." caption="Figure 2.23. Checking that the JSON output from an image upload is stored in Amazon S3." >}}

{{< figure src="images/worklog/figure-2-24.webp" alt="Reviewing the image-processing Lambda function’s execution logs in Amazon CloudWatch." caption="Figure 2.24. Reviewing the image-processing Lambda function’s execution logs in Amazon CloudWatch." >}}

{{< figure src="images/worklog/figure-2-25.webp" alt="Monitoring metrics for the image-processing Lambda function." caption="Figure 2.25. Monitoring metrics for the image-processing Lambda function." >}}

## Source records

Daily Worklog and the internship journal.

The AWS activities this week describe practice labs. The SCAMMAZE deployment lab remains **PLANNED**.
