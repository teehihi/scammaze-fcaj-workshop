---
title: "Workshop: Cloud Save in SCAMMAZE V2"
weight: 5
chapter: false
pre: " <b> 5. </b> "
menuTitle: "Workshop"
---

This lab integrates **cross-device checkpoint backup and restore** into the existing SCAMMAZE V2 game. Amazon Cognito, API Gateway, Lambda, DynamoDB, IAM and CloudWatch Logs operate the save path; the frontend is on Vercel.

- [Open the playable demo](https://scammaze-fcaj-demo.vercel.app/)
- [Start the walkthrough](./5.1-workshop-overview/)
- [Test save and continue](./5.12-testing/)
- [Verified evidence and gaps](./5.15-results/)

S3/CloudFront model delivery, analytics and background sync are outside this deployment. SAM's S3 staging bucket packages Lambda only.

{{< section-links >}}
