---
title: "Workshop overview"
weight: 1
chapter: false
pre: " <b> 5.1. </b> "
---

**Audience:** First-time AWS console users with access to an approved sandbox. **Time:** 45–60 minutes plus any credential/setup time. **Region:** Asia Pacific (Singapore), ap-southeast-1.

[Playable V2 demo](https://scammaze-fcaj-demo.vercel.app/) · [Exact source revision](https://github.com/teehihi/scam-maze-v2/tree/2e7c2fb31b91504298e6a9995f9a1eec53588d45) · [SAM template](https://github.com/teehihi/scam-maze-v2/blob/2e7c2fb31b91504298e6a9995f9a1eec53588d45/infrastructure/fcaj-cloud-save/template.json)

The demo stack name is **scammaze-fcaj-cloud-save**. The deployed parameters are **GameOrigin = http://localhost:5174** and **AdditionalGameOrigin = https://scammaze-fcaj-demo.vercel.app**. Use your own Cognito prefix and stable Vercel hostname if repeating the workshop in your sandbox.

## Objectives

- **Account A:** Back up Alex’s checkpoint on device 1. Sign in to the same account on device 2 and resume from that checkpoint.
- **Account B:** Cannot read account A’s cloud save.
- **Guest mode:** Continue using local browser saves without signing in.

The lab uses **manual backup**. Autosave is optional.

## Reproduce the lab

Start with [5.2 Prepare the sandbox and tools](../5.2-prerequiste/). After preparing the pinned source, complete the [5.5 guest deployment](../5.5-local-development/) before starting SAM.
