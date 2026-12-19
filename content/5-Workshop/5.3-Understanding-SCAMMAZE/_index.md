---
title: "How SCAMMAZE checkpoints work"
weight: 3
chapter: false
pre: " <b> 5.3. </b> "
---

SCAMMAZE is a first-person 3D game. This lab uses the existing **V2 Chapter 1** and does not change its gameplay. Start in Alex's room and note an identifiable position and objective, for example beside the desk he uses to work on his thesis.

- Save **V3** records the checkpoint, content version, up to **1,000** accepted actions, and a valid position/view angle when available. Actions can include **thesis text typed in the game**; use fictional sample data only.
- Guest mode is still localStorage. Existing automatic checkpoint rules remain; a ringing or active call defers a checkpoint write.
- **Back up** deliberately uploads the current V3 checkpoint, at most **50 KiB**, after confirmation. **Cloud continue** uses the existing chapter loader and replay engine. Incompatible data is rejected instead of silently overwriting the guest save.
- Cloud restore does not immediately write local storage. As play continues, normal autosave on that device may replace its previous local progress.

[V3 save parser](https://github.com/teehihi/scam-maze-v2/blob/3bd4879712bc7d0f86395974395b825cced296ee/apps/game/src/game/saves/saveGame.ts) · [Progress replay](https://github.com/teehihi/scam-maze-v2/blob/3bd4879712bc7d0f86395974395b825cced296ee/apps/game/src/game/saves/chapterProgress.ts).
