---
title: "Test cross-device continue"
weight: 12
chapter: false
pre: " <b> 5.12. </b> "
---

1. **Device/profile A1:** from the game menu select **Sign in for cloud saves**, sign in as A, and return to the game. Start **NEW GAME** and pass the introduction. Stop at an identifiable point (e.g. beside Alex's desk), note the objective and position. When a call is neither ringing nor active, press **Esc → Save and return to menu**. Local **CONTINUE** should now be available.
2. In the bottom-right of the menu, open **Cloud save → Back up** and confirm after reading the warning that checkpoint data can include thesis text typed in game. Only save synthetic lab text. A newly created slot can return **GET 404**, then **PUT 200**, followed by the success message. If you capture DevTools **Network**, show only Method/Status; don't show Headers, Payload or Response.
3. **Device/profile A2:** use a browser profile or device with no local progress. Check local **CONTINUE** unavailable before login, sign in as the same A, choose **Cloud save → Cloud continue**, check the timestamp and confirm. Expect **GET 200** and the same objective and place in gameplay, not just a successful loading screen. Note any actual discrepancy in restored position instead of claiming a match without checking.
4. **Device/profile B:** sign in with B, choose **Cloud continue** before making any B backup. Expect **GET 404**/“This account has no cloud save.” This illustrates per-account slot selection; the separate mock API test checks that B cannot read, overwrite, or delete A's slot even with its revision metadata.
5. **Optional deletion**: with permission, delete only the synthetic A backup. Select **Cloud save → Delete cloud save → confirm**; expect **DELETE 204** followed by no cloud save, with local **CONTINUE** still available. A stale revision yields **409** without retry/overwrite. Label the automated mocked conflict test separately unless the team also tested this in the live sandbox.

| File | Expected evidence | Status |
| --- | --- | --- |
| 15-game-a-backed-up.png | A1 backup success, optionally PUT 200 | Pending |
| 16-game-a2-continued.png | A2 in the comparable gameplay checkpoint | Pending |
| 17-game-b-isolated.png | No cloud save for B | Pending |
| 18-game-a-deleted.png | Optional: cloud deleted, local Continue remains | Pending |

Only one slot per account, up to **50 KiB** of a compatible V3 checkpoint. No automatic sync, cross-region recovery, or production SLA is claimed.
