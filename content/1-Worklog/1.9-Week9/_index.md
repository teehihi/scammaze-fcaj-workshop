---
title: "Week 9 Worklog"
weight: 9
chapter: false
pre: " <b> 1.9. </b> "
---

**Date range:** 23–27 November 2026

## Weekly objectives

- Worked on Chapter 1 street interactions and bus route 06.
- Also explored how to serve the 3D game assets without tying their delivery to a backend for player progress.


## Daily worklog

{{< worklog-table >}}

{{< worklog-entry day="Day 1" date="23 November 2026" topic="Reviewing the game architecture" >}}

Reviewed the SCAMMAZE architecture and compared S3 and CloudFront for static asset delivery with a separate serverless API for progress. This was a candidate design, not a deployment.

{{< /worklog-entry >}}

{{< worklog-entry day="Day 2" date="24 November 2026" topic="Day off" >}}

Day off, as recorded in the internship journal.

{{< /worklog-entry >}}

{{< worklog-entry day="Day 3" date="25 November 2026" topic="Adding Chapter 1 interactions" >}}

Expanded Chapter 1 objectives and NPC dialogue, including the school-impersonation scenario. Added street activity around Chợ Lớn. Improved the mission display, integrated route 06 and reviewed intersection signals and vehicle behavior against the road network.

{{< /worklog-entry >}}

{{< worklog-entry day="Day 4" date="26 November 2026" topic="Exploring cloud saves" >}}

Explored API Gateway, Lambda and DynamoDB for progress saves, including input validation, duplicate requests, permissions and monitoring. Continued work on route 06, its stops and service schedule, and boarding and alighting.

{{< /worklog-entry >}}

{{< worklog-entry day="Day 5" date="27 November 2026" topic="Reviewing permissions, costs and travel" >}}

Reviewed least-privilege IAM and estimated serverless costs. Refined the Chapter 1 UI and street/bus interactions and noted the questions to address in the Workshop.

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Weekly outcomes

The first chapter gained more street activity and clearer mission guidance. Route 06 gave players a transport option alongside walking. The AWS research clarified which responsibilities belong to static asset delivery and which belong to an authenticated progress API.

**References:** [SCAMMAZE](https://github.com/teehihi/scam-maze) · [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html) · [AWS Pricing Calculator](https://calculator.aws/)
