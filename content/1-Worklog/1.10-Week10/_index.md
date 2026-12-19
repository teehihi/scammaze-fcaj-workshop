---
title: "Week 10 Worklog"
weight: 10
chapter: false
pre: " <b> 1.10. </b> "
---

**Date range:** 30 November–6 December 2026

## Objectives

I focused on making the expanded Saigon map part of Chapter 1 gameplay, while turning the AWS proposal into a concrete design for a player-progress API that could be tested and costed.

## Daily work

| Date | Work and outcome |
| --- | --- |
| 30 November | Connected playable parts of the Saigon map, refined public-space lighting and reviewed transport missions, dialogue and Pechonimex service-station interactions before playtesting. Reviewed the candidate AWS workflow and its operating assumptions. |
| 1 December | Checked road continuity, traffic, textures, lighting and rendering performance. Revised the proposed cloud data flow around actual game actions. |
| 2 December | Refined world detail and traffic interactions. Defined API inputs and IAM access for progress storage; leaderboard storage remained a design option. |
| 3 December | Playtested Chapter 1 navigation and interactions. Prepared validation, error-handling and monitoring scenarios for the proposed AWS integration. |
| 4 December | Reviewed how the three Chapter 1 missions connect to dialogue, devices and the open world. Consolidated the technical design, cost assumptions and Workshop test plan. |

## Outcomes

The expanded world included new residential areas, parks, shops, a service station and a showroom. I reviewed the relationship between the three missions and their in-world actions, including transport and conversations. For AWS, this week covered API and access design, monitoring requirements and cost estimation. The [Workshop results](../../5-workshop/5.15-results/) document the later deployment separately.

**References:** [SCAMMAZE](https://github.com/teehihi/scam-maze) · [AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) · [Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) · [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) · [AWS Pricing Calculator](https://calculator.aws/)
