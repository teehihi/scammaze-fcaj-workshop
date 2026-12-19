---
title: "Week 9 Worklog"
weight: 9
chapter: false
pre: " <b> 1.9. </b> "
---

**Date range:** 23–29 November 2026

## Objectives

This week I worked on Chapter 1 street interactions and bus route 06. Separately, I explored how to serve the 3D game assets without tying their delivery to a backend for player progress.

## Daily work

| Date | Work and outcome |
| --- | --- |
| 23 November | Reviewed the SCAMMAZE architecture and compared S3 and CloudFront for static asset delivery with a separate serverless API for progress. This was a candidate design, not a deployment. |
| 24 November | Day off, as recorded in the internship journal. |
| 25 November | Expanded Chapter 1 objectives and NPC dialogue, including the school-impersonation scenario. Added street activity around Chợ Lớn. Improved the mission display, integrated route 06 and reviewed intersection signals and vehicle behavior against the road network. |
| 26 November | Explored API Gateway, Lambda and DynamoDB for progress saves, including input validation, duplicate requests, permissions and monitoring. Continued work on route 06, its stops and service schedule, and boarding and alighting. |
| 27 November | Reviewed least-privilege IAM and estimated serverless costs. Refined the Chapter 1 UI and street/bus interactions and noted the questions to address in the Workshop. |

## Outcomes

The first chapter gained more street activity and clearer mission guidance. Route 06 gave players a transport option alongside walking. The AWS research clarified which responsibilities belong to static asset delivery and which belong to an authenticated progress API.

**References:** [SCAMMAZE](https://github.com/teehihi/scam-maze) · [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html) · [AWS Pricing Calculator](https://calculator.aws/)
