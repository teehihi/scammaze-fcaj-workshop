---
title: "Week 12 Worklog"
weight: 12
chapter: false
pre: " <b> 1.12. </b> "
---

**Date range:** 14–18 December 2026 (Monday–Friday)

## Objectives

Refine Chapter 1 interactions and make the Saigon Centre reconstruction navigable at player level. Prepare the configuration and test plan for the Cloud Save Workshop.

## Daily work

| Date | Work and result |
| --- | --- |
| 14 December | Integrated the Chapter 1 checkpoint and scene-testing flow. Refined pedestrian access at Bình Tây and reviewed how Hạnh's rice stall opens, closes and serves customers according to the chapter clock. [Chapter Lab](https://github.com/teehihi/scam-maze-v2/pull/21) · [Stall schedule](https://github.com/teehihi/scam-maze-v2/pull/25) · [Dining](https://github.com/teehihi/scam-maze-v2/pull/27) |
| 15 December | Reviewed the Saigon Centre floor layout and references with the team, focusing on routes, tenant locations and signage. Discussed narrowing the Workshop to AWS components that serve and can be tested in the game. [Mall reconstruction](https://github.com/teehihi/scam-maze-v2/pull/26) |
| 16 December | Compared the mall work against references at player viewing distance. Reviewed tenant identities, display fixtures and materials and grouped feedback by location. [Team changes by floor](https://github.com/teehihi/scam-maze-v2/pull/26/commits) |
| 17 December | Reviewed the walkthrough from Lê Lợi into Level 1 and inspected nearby floor and railing treatments. Integrated the team's reconstruction into V2. The tenant inventory is a layout check, not a claim that every interior is finished. [Walkthrough](https://github.com/teehihi/scam-maze-v2/commit/6bd3b248) · [Integration](https://github.com/teehihi/scam-maze-v2/commit/1f741c93) |
| 18 December | Tested staggered guest arrivals on L1 and B2. Refined foot placement, turning, arm swing and bag alignment, and reviewed GoGi staff motion separately. These were preview and refinement activities. [Guest preview](https://github.com/teehihi/scam-maze-v2/commit/d697271) · [Walk refinement](https://github.com/teehihi/scam-maze-v2/commit/72288889) |

## AWS preparation

Reviewed the existing local checkpoint flow before introducing cloud storage. Prepared the configuration steps for Cognito sign-in, per-account permissions, API origins and CloudWatch troubleshooting. Defined the first acceptance cases: save in one browser and restore with the same account in another. This is configuration preparation and trial work, not a claim that the public AWS release happened within this workweek. Actual deployment and measured outcomes appear in the [Workshop results](../../5-workshop/5.15-results/).

## Outcomes

Chapter 1 had a clearer checkpoint and street-food flow, the mall layout included the Level 1 approach, and guest movement was available for preview. The AWS scope was ready for the next configuration and validation step.
