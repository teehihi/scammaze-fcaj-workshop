---
title: "Cross-browser acceptance tests"
weight: 12
chapter: false
pre: " <b> 5.12. </b> "
---

## 1. Prepare independent profiles

Use the same registered **HTTPS Production origin** on every profile/device. Prepare A and B through [Cognito](../5.9-dynamodb-cognito/). A1 plays first; A2 is a fresh browser profile; a physical-device trial is separate. Profile B has no backup. If comparing requests, open **DevTools → Network**, filter **/v1/save**, and use Method/Status. Preserve the log across navigations if needed.

The current source offers optional **Enable autosave** per sign-in session and **Esc → Save now**. Leave autosave off for this manual acceptance case so each cloud request matches the action you are testing.

## 2. Back up and restore

1. On A1 choose **Sign in for cloud saves**, authenticate as A and return to the menu. Select **NEW GAME**, read the opening notice and wait until the room is playable. Stop at a recognizable place and note the objective and progress. With no ringing or ongoing call, press **Esc → Return to main menu**. This actual Chapter 1 control writes the local checkpoint before returning.
2. Local **CONTINUE** should be available. Choose **Cloud save → Back up** in the bottom-right, review the warning and confirm. Expect **Saved. Sign in with the same account on another device to continue.** The first GET may be **404** for a new slot, then **PUT 200**.
3. Open the same HTTPS URL on A2 without starting a new game. On a clean browser profile, **CONTINUE** is disabled before sign-in. Sign in as the same A and return to the menu. The game checks the cloud slot (**GET 200**); **CONTINUE** becomes available and displays **Continue from your cloud save**. Select it and compare the location, objective and progress with A1. If A2 already has a valid local save, **CONTINUE** prefers that local save. To choose the cloud checkpoint explicitly, select **Cloud save → Cloud continue**, check the timestamp and confirm.
4. On profile B, sign in as B and choose **Cloud save → Cloud continue** without backing up a B slot. Expect **GET 404** and **This account has no cloud save**. If B also has no local checkpoint, **CONTINUE** stays disabled. This exercises per-account slot selection. The mocked tests separately check that B cannot use A's revision metadata to update or delete A's slot.

{{< figure src="images/workshop/15-a1-sao-luu.png" alt="A1: the in-game Save now confirmation at GoGi, before upload." caption="A1: the in-game Save now confirmation at GoGi, before upload." >}}

{{< figure src="images/workshop/16-a2-tiep-tuc.png" alt="A2: Continue is available and the Cloud save panel is open." caption="A2: Continue is available and the Cloud save panel is open." >}}

{{< figure src="images/workshop/17-a2-khoi-phuc.png" alt="A2 returns to the GoGi area with the objective and progress visible in the HUD." caption="A2 returns to the GoGi area with the objective and progress visible in the HUD." >}}

{{< figure src="images/workshop/18-b-khong-co-save.png" alt="B: the game reports no cloud save, and Continue is disabled." caption="B: the game reports no cloud save, and Continue is disabled." >}}

## 3. Additional acceptance cases

| Case | Action | Expected |
| --- | --- | --- |
| Guest fallback | Play through a checkpoint on the guest build or local guest session. | Local Continue still works without Cognito. |
| Optional cloud deletion | For your own demo save choose **Cloud save → Delete cloud save → confirm**. | **DELETE 204**, then cloud GET **404**; local Continue stays available. |
| Stale revision | Run **node --test infrastructure/fcaj-cloud-save/api.test.mjs** from the source repository. | Mock concurrent updates from one revision yield one **200** and one **409**, without auto-overwrite. |

See [Results](../5.15-results/) for observed evidence versus acceptance cases.

## Sign in from in-game Settings

If you are already playing as a guest, choose **Esc → Settings → Sign in to save**. The game saves progress locally before opening Cognito. If the current dialogue blocks checkpoint creation, wait for it to end and try again. Back at the main menu, select **Continue** to resume, then reopen **Settings → Save now** to back up to the cloud.

{{< figure src="images/workshop/setting.png" alt="When signed out, the Cloud Save section in Settings offers Sign in to save." caption="When signed out, the Cloud Save section in Settings offers Sign in to save." >}}
