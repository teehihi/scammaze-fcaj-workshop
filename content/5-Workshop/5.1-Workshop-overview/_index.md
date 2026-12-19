---
title: "Workshop overview"
weight: 1
chapter: false
pre: " <b> 5.1. </b> "
---

**Audience:** First-time AWS console users with access to an approved sandbox. **Time:** 45–60 minutes plus any credential/setup time. **Region:** Asia Pacific (Singapore), ap-southeast-1.

[Playable V2 demo](https://scammaze-fcaj-demo.vercel.app/) · [Exact source revision](https://github.com/teehihi/scam-maze-v2/tree/ffe6117f28b69976312d59be58e359886067d08a) · [SAM template](https://github.com/teehihi/scam-maze-v2/blob/ffe6117f28b69976312d59be58e359886067d08a/infrastructure/fcaj-cloud-save/template.json)

**What you will prove:** Player A saves Alex's Chapter 1 checkpoint on device 1, signs into the same account on device 2, and resumes it. Account B cannot see A's slot. The guest game still uses local saves. The verification baseline uses manual upload, not the optional autosave feature.

The demo stack name is **scammaze-fcaj-cloud-save**. The deployed parameters are **GameOrigin = http://localhost:5174** and **AdditionalGameOrigin = https://scammaze-fcaj-demo.vercel.app**. Use your own Cognito prefix and stable Vercel hostname if repeating the workshop in your sandbox.

## Reproduce the lab

Start with [5.2 Prepare the sandbox and tools](../5.2-prerequiste/). After preparing the pinned source, complete the [5.5 guest deployment](../5.5-local-development/) before starting SAM.
