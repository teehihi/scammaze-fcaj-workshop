---
title: "Week 12 Worklog"
weight: 12
chapter: false
pre: " <b> 1.12. </b> "
---

**Date range:** 14–18 December 2026 (Monday–Friday)

## Weekly objectives

- Refine Chapter 1 interactions and make the Saigon Centre reconstruction navigable at player level.
- Set up the local cloud save integration in stages, from sign-in to the API and per-account storage.


## Daily worklog

{{< worklog-table >}}

{{< worklog-entry day="Day 1" date="14 December 2026" topic="Finalizing Chapter 1 and the food stall" >}}

Integrated the Chapter 1 checkpoint flow, preserving Alex's position on Continue instead of returning to the room if the saved location is blocked. Added focused tests for resuming partially completed meal interactions. Refined pedestrian access at Bình Tây and reviewed how Hạnh's rice stall opens, closes and serves customers according to the chapter clock. [Chapter Lab](https://github.com/teehihi/scam-maze-v2/pull/21) · [Stall schedule](https://github.com/teehihi/scam-maze-v2/pull/25) · [Dining](https://github.com/teehihi/scam-maze-v2/pull/27)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 2" date="15 December 2026" topic="Checking the Saigon Centre floor plan" >}}

Reviewed the Saigon Centre floor layout and references with the team, focusing on routes, tenant locations and signage. Narrowed the AWS Workshop to cross-device checkpoint backup and restore inside the game, rather than a separate app. [Mall reconstruction](https://github.com/teehihi/scam-maze-v2/pull/26)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 3" date="16 December 2026" topic="Reviewing mall signage and materials" >}}

Compared the mall work against references at player viewing distance. Reviewed tenant identities, display fixtures and materials and grouped feedback by location. [Team changes by floor](https://github.com/teehihi/scam-maze-v2/pull/26/commits)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 4" date="17 December 2026" topic="Checking the entrance from Lê Lợi to Level 1" >}}

Reviewed the walkthrough from Lê Lợi into Level 1 and inspected nearby floor and railing treatments. Integrated the team's reconstruction into V2. The tenant inventory is a layout check, not a claim that every interior is finished. [Walkthrough](https://github.com/teehihi/scam-maze-v2/commit/6bd3b248) · [Integration](https://github.com/teehihi/scam-maze-v2/commit/1f741c93)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 5" date="18 December 2026" topic="Playtesting mall NPCs" >}}

Tested staggered guest arrivals on L1 and B2. Refined foot placement, turning, arm swing and bag alignment, and reviewed GoGi staff motion separately. These were preview and refinement activities. [Guest preview](https://github.com/teehihi/scam-maze-v2/commit/d697271) · [Walk refinement](https://github.com/teehihi/scam-maze-v2/commit/72288889)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Staged local integration

1. **Sign-in:** Prepared local Cognito sign-in settings and the return flow to the game. Kept the login callback separate from the origin used to call the API and used port `5174` for the local game.
2. **Checkpoint API and storage:** Prepared the read and write path in stages: API Gateway accepts `/v1/save` requests, Lambda validates the checkpoint, and DynamoDB stores one save per account. Select the save by the authenticated identity, not a user ID supplied by the browser.
3. **Game integration and test preparation:** Prepared the API integration and acceptance cases: guest play still uses local saves, the same account can retrieve its checkpoint in another browser, and requests without a token are rejected. Prepared CloudWatch logging and limited table access permissions.

These configuration steps are grouped by implementation order; the local work has no separate daily commit timestamps. The public demo was deployed on **19 December**; see the [Workshop results](../../5-workshop/5.15-results/).

## Weekly outcomes

Integrated the Chapter 1 checkpoint and dining changes, connected the Lê Lợi approach to Level 1, and made guest movement available for preview. The AWS work moved from defining the checkpoint integration to setting up its individual components before the public demo.
