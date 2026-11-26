---
title: "Workshop Overview"
weight: 1
chapter: false
pre: " <b> 5.1. </b> "
---

SCAMMAZE is a first-person scam-awareness simulation. Play Chapter 1, *The Urgent Call*, to explore how a false claim can be followed by a second deception and how a debrief links decisions to evidence.

## Audience and objectives

This workshop is for learners with basic Git, JavaScript and AWS familiarity. You will run the two frontend applications locally, trace an action from the scene to the narrative reducer, and explain where the browser keeps checkpoint state. In the later lab, you will design and validate private static hosting, authenticated checkpoint sync, and cost controls.

## Expected outputs and scope

| Track | Expected output |
| --- | --- |
| **IMPLEMENTED** local frontend | Landing portal, game menu, Chapter 1, and local continue flow. |
| **PLANNED** AWS lab | Private S3 origin and CloudFront delivery, Cognito sign-in, API Gateway and Lambda sync, and DynamoDB storage. |
| **PLANNED** operations | Least-privilege IAM and reproducible SAM deployment, CloudWatch alarms, AWS Budgets and verified cleanup. |

Follow the workshop in order. The local exercise establishes a baseline before the cloud steps are filled in with observed results. See the [project overview](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/README.md).
