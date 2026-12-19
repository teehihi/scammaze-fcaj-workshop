---
title: "Workshop overview"
weight: 1
chapter: false
pre: " <b> 5.1. </b> "
---

**Audience:** First-time AWS console users with access to an approved sandbox. **Time:** 45–60 minutes plus any credential/setup time. **Region:** Asia Pacific (Singapore), ap-southeast-1.

[Playable V2 demo](https://scammaze-fcaj-demo.vercel.app/) · [Exact source revision](https://github.com/teehihi/scam-maze-v2/tree/b7c10c68d09c52e6d7050543567eb15ce32e6cf9) · [SAM template](https://github.com/teehihi/scam-maze-v2/blob/3bd4879712bc7d0f86395974395b825cced296ee/infrastructure/fcaj-cloud-save/template.json)

**What you will prove:** Player A saves Alex's Chapter 1 checkpoint on device 1, signs into the same account on device 2, and resumes it. Account B cannot see A's slot. The guest game still uses local saves. Cloud upload is opt-in and manual, not automatic sync.

The demo stack name is **scammaze-fcaj-cloud-save**. The deployed parameters are **GameOrigin = http://localhost:5175** and **AdditionalGameOrigin = https://scammaze-fcaj-demo.vercel.app**. The source template's GameOrigin default is **http://localhost:5174**, not the override used in this demo. Use your own Cognito prefix and stable Vercel hostname if repeating the workshop in your sandbox.

**Evidence rule:** Do not publish a screenshot until you have the real, redacted result. A pending caption does not prove a step ran. Never capture passwords, tokens, authorization headers, OAuth callback URLs, account identifiers, emails, or save contents. Use controlled demo users and synthetic game text only.
