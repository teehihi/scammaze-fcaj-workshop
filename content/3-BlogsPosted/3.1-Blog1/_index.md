---
title: "Introduction to Serverless Architecture for SCAMMAZE"
weight: 1
chapter: false
pre: " <b> 3.1. </b> "
menuTitle: "Blog 1"
---

{{% notice warning %}}
Status: Draft — Not yet published
{{% /notice %}}

- Publication URL — [EVIDENCE REQUIRED: Article link]
- Publication date — [EVIDENCE REQUIRED: Date published]
- AWS Study Group link — [EVIDENCE REQUIRED: Group post URL]
- Screenshot evidence — [EVIDENCE REQUIRED: Approved publication capture]


## Introduction and problem

SCAMMAZE renders a first-person investigation and processes narrative decisions in the browser. Checkpoints currently live in local storage. Cross-device progress is a separate problem: it requires a durable store and account identity, even though walking, inspecting and choosing responses can remain local.

## Technical concepts and proposed architecture

**PLANNED.** Serverless components handle requests on demand. CloudFront serves versioned frontend assets from a private S3 origin. A signed-in user can call API Gateway with a Cognito access token. A Lambda handler enforces the checkpoint schema and delegates a conditional write to DynamoDB. A guest can use the browser save path. SAM defines the repeatable lab environment while CloudWatch records operational metrics.

## Implementation, security and cost

Begin with one checkpoint read and one revision-aware write. Test the full path with two test accounts, a stale revision and an expired token. Keep the local checkpoint available during timeouts, and make retries bounded. Derive ownership from verified claims and scope the runtime IAM policy to the necessary table actions. Keep tokens and save contents out of logs.

Baseline cost depends on CDN transfer, API and Lambda usage, DynamoDB access and log retention. Measure the volume for each independently. Sending every action to the API would increase both requests and logs without helping guests play.

## Learning outcomes

A reader should be able to draw the browser/cloud boundary and explain how each managed component helps deliver the app or protect optional cloud features.

## References

- [SCAMMAZE architecture](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/architecture/OVERVIEW.md)
- [AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html)
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
