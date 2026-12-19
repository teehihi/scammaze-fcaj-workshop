---
title: "Week 11 Worklog"
weight: 11
chapter: false
pre: " <b> 1.11. </b> "
---

**Date range:** 7–11 December 2026 (Monday–Friday)

## Objectives

Improve Chapter 1 travel on foot and by bus, resolve map obstructions, and prepare the room-rental mission. Continue evaluating optional AWS progress storage without disrupting guest play.

## Daily work

| Date | Work and result |
| --- | --- |
| 7 December | Set route 06 to follow the in-game clock and added onboard fare collection after Alex takes a seat. [Timetable](https://github.com/teehihi/scam-maze-v2/pull/6) · [Conductor](https://github.com/teehihi/scam-maze-v2/pull/7) |
| 8 December | Added Thị Nghè storefront models and tested them on existing lots, with changes to alley surfaces and lighting. [Frontage review](https://github.com/teehihi/scam-maze-v2/pull/8) |
| 9 December | Refined the paper-ticket handoff using existing rigs, enabled more Thị Nghè street detail and improved reflections in motion. Restored repeat ordering at Phin Nhỏ. [Ticket handoff](https://github.com/teehihi/scam-maze-v2/pull/18) · [Street detail](https://github.com/teehihi/scam-maze-v2/pull/14) · [Repeat orders](https://github.com/teehihi/scam-maze-v2/pull/12) |
| 10 December | Loaded the reviewed Saigon editor layout by default, removed overlapping pavement and paint, and cleared the boarding-house approach. [Layout](https://github.com/teehihi/scam-maze-v2/commit/0a649d6) · [Entrance](https://github.com/teehihi/scam-maze-v2/commit/fbf210a) |
| 11 December | Reviewed the room-rental deposit mission: the listing, viewing appointment, deposit request and the choices available once warning signs appear. Prepared dialogue, NPC behavior and choice outcomes for integration. This is preparation, not the date of the [later merge](https://github.com/teehihi/scam-maze-v2/pull/21). |

## Outcomes

Route 06 now followed the simulation clock, and the editor layout reached the playable map. The AWS work remained preparatory: define the progress API and identify the authentication, IAM and monitoring configuration needed. No public AWS deployment is credited to this week.
