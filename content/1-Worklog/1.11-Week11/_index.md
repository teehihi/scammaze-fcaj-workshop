---
title: "Week 11 Worklog"
weight: 11
chapter: false
pre: " <b> 1.11. </b> "
---

**Date range:** 7–11 December 2026 (Monday–Friday)

## Objectives

Improve Chapter 1 travel on foot and by bus, resolve map obstructions, and prepare the room-rental mission. Prepare the game's checkpoint integration for cloud saves without disrupting guest play.

## Daily work

| Date | Work and result |
| --- | --- |
| 7 December | Set route 06 to follow the in-game clock and matched the shelter timetable to actual arrivals and removed on-demand dispatch. Added the ₫7,000 onboard fare after departure, without charging players again for existing mission tickets. [Timetable](https://github.com/teehihi/scam-maze-v2/pull/6) · [Conductor](https://github.com/teehihi/scam-maze-v2/pull/7) |
| 8 December | Added Thị Nghè storefront models and tested them on existing lots, with changes to alley surfaces and lighting. [Frontage review](https://github.com/teehihi/scam-maze-v2/pull/8) |
| 9 December | Refined the paper-ticket handoff using existing rigs, enabled more Thị Nghè street detail and improved reflections in motion. Restored repeat ordering at Phin Nhỏ with separate authorization for each order and recovery of pending transfers through Continue. [Ticket handoff](https://github.com/teehihi/scam-maze-v2/pull/18) · [Street detail](https://github.com/teehihi/scam-maze-v2/pull/14) · [Repeat orders](https://github.com/teehihi/scam-maze-v2/pull/12) |
| 10 December | Loaded the reviewed Saigon editor layout by default, removed overlapping pavement and paint, and cleared the boarding-house approach. [Layout](https://github.com/teehihi/scam-maze-v2/commit/0a649d6) · [Entrance](https://github.com/teehihi/scam-maze-v2/commit/fbf210a) |
| 11 December | Reviewed the room-rental deposit mission: the listing, viewing appointment, deposit request and the choices available once warning signs appear. Prepared dialogue, NPC behavior and choice outcomes for integration. This is preparation, not the date of the [later merge](https://github.com/teehihi/scam-maze-v2/pull/21). |

## Local AWS integration work

Traced checkpoint creation through the **Continue** flow. Separated data that needs to sync, such as position and mission progress, from scene rendering. Kept the local save path available for guests without requiring sign-in.

Prepared the interface between the game and the save API. Defined how to validate the checkpoint version before loading and keep the local save when the network is down or no cloud save exists. These steps are listed in implementation order; uncommitted work has no separate daily timestamp.

## Outcomes

Route 06 now followed the simulation clock, and the editor layout reached the playable map. The cloud save work identified where to connect to the existing checkpoint flow while keeping guest play intact. No public AWS deployment took place during this workweek.
