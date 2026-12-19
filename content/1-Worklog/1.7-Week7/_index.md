---
title: "Week 7 Worklog"
weight: 7
chapter: false
pre: " <b> 1.7. </b> "
---

**Date range:** 9–15 November 2026. Daily Worklog records activities from 9 to 13 November.

## Weekly objectives

- Gain practical experience in implementing CI/CD pipelines for serverless applications using GitHub Actions and AWS services.
- Automate application validation, dependency preparation, build, and deployment processes.
- Understand how to integrate GitHub repositories with AWS infrastructure through secure authentication mechanisms.
- Apply OpenID Connect (OIDC) and AWS IAM roles to establish secure authentication between GitHub Actions and AWS.
- Explore deployment strategies, environment-specific configurations, and application lifecycle management.
- Improve application security through IAM permission reviews, secure configuration management, and least-privilege access control.
- Evaluate application performance through AWS Lambda execution duration, memory allocation, and concurrency configurations.
- Use Amazon CloudWatch to monitor application behavior, analyze execution logs, and identify potential operational issues.
- Review deployment reliability, failure handling, and rollback mechanisms.
- Finalize the technical architecture, implementation documentation, and demonstration materials for the FCAJ Workshop Proposal.

## Daily worklog

{{< worklog-table >}}

{{< worklog-entry day="Day 1" date="9 November 2026" >}}

- Review the Product Catalog API and AWS SAM deployment workflow developed in the previous week. Create and organize a GitHub repository for the application, upload the source code, and review the project structure. Prepare deployment configurations and environment-specific parameters to support consistent application deployment.

**References**  [GitHub Documentation](https://docs.github.com/en/get-started) · [AWS SAM Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html) · [AWS CloudFormation Documentation](https://docs.aws.amazon.com/cloudformation/)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 2" date="10 November 2026" >}}

- Explore GitHub Actions and implement a CI workflow to automate source code validation, Python syntax checking, SAM template validation, and application build processes. Configure the required workflow permissions and repository secrets. Establish secure authentication between GitHub Actions and AWS using OpenID Connect (OIDC) and an AWS IAM role

**References**  [GitHub Actions Documentation](https://docs.github.com/en/actions) · [GitHub Actions OIDC Documentation](https://docs.github.com/en/actions/concepts/security/openid-connect) · [AWS IAM Documentation](https://docs.aws.amazon.com/iam/)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 3" date="11 November 2026" >}}

- Extend the CI workflow into a complete CI/CD pipeline by integrating automated AWS SAM deployment. Configure deployment commands, AWS region parameters, and CloudFormation stack settings. Trigger the workflow through GitHub code changes, monitor pipeline execution, and verify that the updated application is successfully deployed to AWS. Explore deployment failure handling and rollback mechanisms.

**References**  [AWS SAM CI/CD Documentation](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-cicd-overview.html) · [AWS CloudFormation Documentation](https://docs.aws.amazon.com/cloudformation/) · [GitHub Actions Documentation](https://docs.github.com/en/actions) · [AWS SAM Deployment Preferences](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-deploymentpreference.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 4" date="12 November 2026" >}}

- Review application security and performance configurations. Evaluate IAM permissions, OIDC trust policies, environment variables, and sensitive configuration management. Examine AWS Lambda memory allocation, execution duration, and concurrency settings. Use Amazon CloudWatch Logs and Metrics to analyze application behavior, identify potential performance issues, and review monitoring practices.

**References**  [AWS Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html) · [AWS IAM Documentation](https://docs.aws.amazon.com/iam/) · [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/) · [AWS Secrets Manager Documentation](https://docs.aws.amazon.com/secretsmanager/)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 5" date="13 November 2026" >}}

- Perform final application and CI/CD pipeline validation. Review automated build and deployment results, application functionality, security configurations, monitoring, and operational reliability. Evaluate the implementation based on the AWS Well-Architected Framework, including security, reliability, performance efficiency, and cost optimization. Update architecture diagrams, document deployment procedures, and prepare technical demonstration materials for the FCAJ Workshop Proposal.

**References**  [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS Serverless Applications Lens](https://docs.aws.amazon.com/wellarchitected/latest/serverless-applications-lens/welcome.html) · [AWS Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html) · [AWS Pricing Calculator](https://calculator.aws/)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Weekly outcomes

- CI/CD Implementation: Gained practical experience in designing and implementing automated CI/CD workflows using GitHub Actions to validate, build, and deploy serverless applications.
- Deployment Automation: Integrated AWS SAM and CloudFormation deployment processes into GitHub Actions, enabling application updates to be deployed automatically following changes to the main branch.
- Secure AWS Authentication: Implemented an understanding of GitHub Actions OpenID Connect (OIDC) integration with AWS IAM roles, reducing the need to store long-term AWS access credentials in the repository.
- Repository and Workflow Management: Organized the serverless application source code on GitHub and developed automated workflows for application validation and deployment.
- Application Security: Improved understanding of IAM permission management, OIDC trust policies, environment configuration, and least-privilege access control.
- Performance and Monitoring: Explored AWS Lambda performance configurations, including memory allocation, execution duration, and concurrency, while using Amazon CloudWatch to monitor application behavior.
- Deployment Reliability: Strengthened knowledge of deployment verification, workflow failure handling, rollback concepts, and operational best practices.
- Production Readiness: Reviewed application security, reliability, performance efficiency, and cost optimization based on the AWS Well-Architected Framework.
- Workshop Proposal Development: Consolidated technical documentation, CI/CD workflows, architecture diagrams, deployment procedures, and demonstration materials for the FCAJ Workshop Proposal.

## Journal figures

These figures come from my internship journal. Some screenshots hide account and resource identifiers.

{{< figure src="images/worklog/figure-2-33.webp" alt="The Week 6 Product Catalog API repository." caption="Figure 2.33. The Week 6 Product Catalog API repository." >}}

{{< figure src="images/worklog/figure-2-34.webp" alt="Configuring the GitHub Actions OIDC identity provider in AWS IAM." caption="Figure 2.34. Configuring the GitHub Actions OIDC identity provider in AWS IAM." >}}

{{< figure src="images/worklog/figure-2-35.webp" alt="Repository secret configuration in GitHub Actions." caption="Figure 2.35. Repository secret configuration in GitHub Actions." >}}

{{< figure src="images/worklog/figure-2-36.webp" alt="A GitHub Actions workflow run at the AWS credentials configuration step." caption="Figure 2.36. GitHub Actions configuring AWS credentials during the validation, build and deploy workflow run." >}}

## Source records

Daily Worklog and the internship journal.

The AWS activities this week describe practice labs. The SCAMMAZE deployment lab remains **PLANNED**.
