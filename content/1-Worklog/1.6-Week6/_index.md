---
title: "Week 6 Worklog"
weight: 6
chapter: false
pre: " <b> 1.6. </b> "
---

**Date range:** 2–8 November 2026

## Weekly objectives

- Gain practical experience in automating AWS infrastructure deployment using Infrastructure as Code (IaC).
- Learn and apply AWS Serverless Application Model (SAM) to define, build, validate, and deploy serverless resources.
- Utilize AWS CloudShell as a browser-based development environment to manage and deploy AWS resources without requiring a local development setup.
- Design and implement a new serverless application using AWS Lambda, Amazon API Gateway, and Amazon DynamoDB.
- Organize application source code and infrastructure configuration into a structured and maintainable project.
- Improve application reliability through input validation, exception handling, and functional testing.
- Explore CI/CD concepts and understand how automated workflows can improve application build and deployment processes.
- Review application architecture, IAM security configurations, monitoring practices, and deployment procedures.
- Finalize technical implementation documentation and supporting materials for the FCAJ Workshop Proposal.

## Daily worklog

{{< worklog-table >}}

{{< worklog-entry day="Day 1" date="2 November 2026" >}}

- Explore AWS CloudShell as a browser-based development environment. Review the available development tools, including AWS CLI, AWS SAM CLI, Python, and Git. Initialize a new serverless application project and organize its directory structure, Lambda source code, and infrastructure configuration files.

**References**  [AWS SAM Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html) · [AWS SAM CLI Documentation](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-command-reference.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 2" date="3 November 2026" >}}

- Design and implement a new Serverless Product Catalog API. Define the application architecture, REST API endpoints, and data structure for product management. Develop AWS Lambda functions using Python to handle product creation, retrieval, updating, and deletion. Configure Amazon DynamoDB as the application's data storage service.

**References**  [AWS Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) · [Amazon DynamoDB Developer Guide](https://docs.aws.amazon.com/pdfs/amazondynamodb/latest/developerguide/dynamodb-dg.pdf) · [Amazon API Gateway Documentation](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 3" date="4 November 2026" >}}

- Define the serverless infrastructure using AWS SAM and Infrastructure as Code. Configure Lambda functions, API Gateway endpoints, DynamoDB tables, IAM execution roles, and environment variables in the template.yaml file. Validate the SAM template, build the application, and deploy the infrastructure through AWS CloudShell. Review the generated AWS CloudFormation stack and verify the provisioned resources.

**References**  [AWS SAM Template Specification](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification.html) · [AWS CloudFormation Documentation](https://docs.aws.amazon.com/cloudformation/) · [AWS SAM Deployment Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-deploying.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 4" date="5 November 2026" >}}

- Perform functional testing of the deployed Product Catalog API. Validate CRUD operations, test normal requests and invalid inputs, handle missing records, and examine application exceptions. Verify data consistency in Amazon DynamoDB and monitor Lambda execution logs using Amazon CloudWatch. Explore CI/CD concepts and review how GitHub Actions can automate application validation and deployment.

**References**  [AWS Lambda Testing Documentation](https://docs.aws.amazon.com/lambda/latest/dg/testing-guide.html) · [Amazon DynamoDB Documentation](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) · [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/) · [GitHub Actions Documentation](https://docs.github.com/en/actions)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 5" date="6 November 2026" >}}

- Perform end-to-end validation of the serverless application. Review the application architecture, IAM permissions, environment configurations, CloudWatch logs, and deployment consistency. Evaluate application reliability and resource utilization. Update architecture diagrams, organize source code and technical documentation, and consolidate implementation results for the FCAJ Workshop Proposal.

**References**  [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html) · [AWS Serverless Applications Lens](https://docs.aws.amazon.com/wellarchitected/latest/serverless-applications-lens/welcome.html) · [AWS SAM Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Weekly outcomes

- Infrastructure as Code: Gained practical experience with AWS SAM and learned how to define and manage serverless infrastructure through declarative configuration templates.
- Cloud-Based Development: Utilized AWS CloudShell as a browser-based development environment to manage application source code, execute deployment commands, and interact with AWS services without requiring a local development setup.
- Serverless Application Development: Designed and implemented a Product Catalog API using AWS Lambda, Amazon API Gateway, and Amazon DynamoDB to support product management operations.
- Infrastructure Deployment: Practiced validating, building, and deploying serverless applications using AWS SAM CLI and AWS CloudFormation.
- Application Testing: Strengthened testing skills by validating REST API operations, handling invalid inputs, checking missing records, and examining application exceptions.
- Monitoring and Reliability: Improved understanding of Lambda execution monitoring, CloudWatch Logs, IAM permissions, and application reliability.
- CI/CD Fundamentals: Explored CI/CD concepts and learned how GitHub Actions can support automated application validation, build, and deployment processes.
- Workshop Proposal Development: Updated technical documentation, architecture diagrams, implementation procedures, and testing strategies to support the FCAJ Workshop Proposal.

## Journal figures

These figures come from my internship journal. Some screenshots hide account and resource identifiers.

{{< figure src="images/worklog/figure-2-26.webp" alt="Directory structure after initializing the AWS SAM project." caption="Figure 2.26. Directory structure after initializing the AWS SAM project." >}}

{{< figure src="images/worklog/figure-2-27.webp" alt="The AWS SAM template for the Product Catalog API." caption="Figure 2.27. The AWS SAM template for the Product Catalog API." >}}

{{< figure src="images/worklog/figure-2-28.webp" alt="Validating and building the project with AWS SAM CLI." caption="Figure 2.28. Validating and building the project with AWS SAM CLI." >}}

{{< figure src="images/worklog/figure-2-29.webp" alt="The AWS SAM CLI deployment result for the Product Catalog API lab." caption="Figure 2.29. The AWS SAM CLI deployment result for the Product Catalog API lab." >}}

{{< figure src="images/worklog/figure-2-30.webp" alt="Product Catalog API resources in the AWS CloudFormation stack." caption="Figure 2.30. Product Catalog API resources in the AWS CloudFormation stack." >}}

{{< figure src="images/worklog/figure-2-31.webp" alt="Create, read, update and delete results from the Product Catalog API test." caption="Figure 2.31. Create, read, update and delete results from the Product Catalog API test." >}}

{{< figure src="images/worklog/figure-2-32.webp" alt="Lambda execution logs for the Product Catalog API in Amazon CloudWatch." caption="Figure 2.32. Lambda execution logs for the Product Catalog API in Amazon CloudWatch." >}}

## Source records

Daily Worklog and the internship journal.

The AWS activities this week describe practice labs. The SCAMMAZE deployment lab remains **PLANNED**.
