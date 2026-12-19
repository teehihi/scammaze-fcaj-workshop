---
title: "Self-Evaluation"
weight: 6
chapter: false
pre: " <b> 6. </b> "
---

I prepared the internship report and workshop documentation individually. My assessment draws on the AWS labs recorded in my journal, the CloudWatch article I published, and my contributions to the shared SCAMMAZE codebase.

<div class="self-evaluation-table" role="region" aria-label="Self-evaluation table" tabindex="0">

| Criterion | Self-rating | Comment |
| --- | --- | --- |
| Technical knowledge | Good | I designed and deployed the Product Catalog API as a serverless lab. I wrote Python Lambda handlers for CRUD operations, defined API Gateway, DynamoDB and IAM roles in AWS SAM, and checked the resources created by CloudFormation. After deployment, I exercised CRUD, invalid inputs and missing records, then compared API responses with DynamoDB state and CloudWatch logs. [Week 6 implementation and results](../1-worklog/1.6-week6/) |
| Research and self-learning | Good | In the image-processing lab, I traced the path from an S3 upload to the Lambda invocation and the JSON output written back to S3. I examined how the event filter and separate input and output paths affect recursive triggers, reviewed the execution role’s S3 permissions, and checked valid and invalid input behavior using the resulting objects and CloudWatch. [Week 5 lab and screenshots](../1-worklog/1.5-week5/) |
| Initiative | Good | I extended the Product Catalog lab beyond the initial CloudShell deployment by setting up a GitHub Actions pipeline. I automated Python syntax checks, SAM validation, build and deployment, and configured GitHub OIDC with an IAM role for short-lived AWS credentials. That gave me a repeatable sequence to review from code change to deployed API. [Week 7 workflow and OIDC evidence](../1-worklog/1.7-week7/) |
| Discipline and responsibility | Good | I followed through on the image-processing lab after the feature test. I recorded the failure cases and monitoring results, removed temporary S3 objects and resources along with their event configuration and IAM permissions, then checked the remaining resources and billing view for avoidable charges. [Week 5 validation and cleanup record](../1-worklog/1.5-week5/) |
| Communication | Good | I published an Amazon CloudWatch article in AWS Study Group VN that explains how to investigate a serverless failure. I used a sample request path to show when to compare API Gateway errors with Lambda metrics, use logs to investigate the cause, and route a CloudWatch alarm to SNS. [Published article and evidence](../3-blogsposted/3.1-blog1/) |
| Teamwork | Good | I integrated Men Le’s rebuilt bus scene into `/testbus`, reusing the game’s optimized 3D assets. With Khanh-glitch, I integrated Chợ Lớn, Route 06 and the optional parcel into Chapter 1. The integration preserved the existing interview and Chú Long encounter and used a single path to account for fare and ride time. [Bus scene integration](https://github.com/teehihi/scam-maze/commit/280845e7e488a3083411bbec88a44d30e8d6144a) · [Chapter 1 integration](https://github.com/teehihi/scam-maze/commit/27c743b4ed4ac38a1083b955aec38b0288438726) |
| Problem-solving | Good | I traced frequent Chapter 1 HUD re-renders to interaction prompts that update as the camera turns and to the task marker storing each position in React state. I memoized the room HUD and moved frame-by-frame marker positioning into a direct DOM update. The task tracker retains only the distance rounded to whole metres. [Optimization commit](https://github.com/teehihi/scam-maze/commit/980732a767c1f150d6508a693c06076018dd7d94) |
| Workshop contribution | Good | I documented the steps to run and verify the current SCAMMAZE frontend and specified checks for the proposed AWS integration. In the game repository, I made the `/testbus` HUD state observable to an end-to-end check and fixed the TypeScript build error. The commit records the browser check from boarding and paying a VND 7,000 fare to sitting, travelling and exiting at Chợ Lớn. [Workshop validation](../5-workshop/5.12-testing/) · [Bus ride verification](https://github.com/teehihi/scam-maze/commit/bd1e84333291f65ba34ddf9688c0874dc8c92787) |
| Time management | Good | I broke the work into milestones with a result I could check at each stage. I used Week 4 to validate a task API, Week 6 to deploy and test the Product Catalog lab, and Week 7 to automate that deployment. The 39 daily records through Week 8 give me a way to trace each week’s objectives, activities and evidence. [Daily Worklog](../1-worklog/) |

</div>

## Strengths

My strength is following a feature through implementation, operation and verification. On AWS, I can trace a request from the API through Lambda to storage and logs. In a browser game, I can identify what changes each frame, narrow the work React has to repeat, and expose the application state needed for a browser check. I record the procedure and evidence so I can revisit the result and explain how I reached it.

## Areas for improvement

I want to make my technical decisions easier to evaluate quantitatively. For rendering changes, I would record frame time before and after on the same machine and along the same path. For the proposed SCAMMAZE deployment, I want to establish pass criteria for account isolation, rollback and request latency, then compare observed resource usage with the cost estimate after a lab deployment.
