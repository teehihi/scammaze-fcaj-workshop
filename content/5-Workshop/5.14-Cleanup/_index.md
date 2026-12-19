---
title: "Cleanup and rollback"
weight: 14
chapter: false
pre: " <b> 5.14. </b> "
---

Use these steps only for a **private sandbox you no longer need**. Keep the shared SCAMMAZE demo available for evaluation. Deleting the stack disables Cloud Save for any deployment that still points to it. Deleting the DynamoDB table removes its data unless you have a backup.

## 1. Record the resources to clean up

1. Sign in to the correct AWS account and select **Asia Pacific (Singapore) — ap-southeast-1**.
2. Open **CloudFormation → Stacks → [STACK_NAME]**. In **Outputs**, note the physical **SaveTable** name. In **Resources**, record the physical IDs of **ProgressApi**, **Users**, **Handler**, and **HandlerLog** so you can verify removal.
3. Save your test evidence. If you still need checkpoints or logs, retain them or make a backup before continuing.

## 2. Disconnect Cloud Save from the lab frontend

1. If you want to keep the web game, open **Vercel → lab project → Settings → Environment Variables**. Remove **VITE_CLOUD_SAVE_API**, **VITE_COGNITO_DOMAIN**, and **VITE_COGNITO_CLIENT_ID** from the environment serving your lab.
2. Open **Deployments → ⋯ → Redeploy** on the deployment for that environment. Wait for **Ready**, open the new URL in a private window, and start a guest session. Environment variable changes do not update existing deployments.
3. If you also run the game locally, remove the three variables from the lab environment configuration and restart Vite.

## 3. Delete the backend stack

1. Open **CloudFormation → Stacks → [STACK_NAME] → Delete**. Check the stack name in the confirmation dialog and select **Delete stack**.
2. In **Events**, wait for the stack-level **DELETE_COMPLETE** event. If the stack disappears from the default list, switch the status filter to **Deleted** and reopen it.
3. If deletion ends in **DELETE_FAILED**, read the reason in **Events**, resolve the named resource issue, and retry. Do not force deletion without knowing which resources will remain.
4. Check the recorded physical IDs in API Gateway, Cognito, and Lambda. The lab HTTP API, user pool, and function should no longer be listed. **DELETE_SKIPPED** is expected for **Saves** because the template sets **DeletionPolicy: Retain** on that table.

## 4. Remove retained data and check resources outside the stack

1. Open **DynamoDB → Tables → [SaveTable]**. Double-check the name and whether you need any data. If the table only contains disposable test data, select **Delete**, enter the confirmation shown in the dialog, and confirm. Wait until the table is no longer listed.
2. Open **CloudWatch → Logs → Log groups** and look up the physical ID of **HandlerLog**. The template manages this group, so stack deletion should already have removed it. If it remains, verify that it belongs to the sandbox before choosing **Actions → Delete log group**. Under **Alarms**, remove only lab-specific alarms that you created, if any.
3. **--resolve-s3** uses a SAM-managed staging bucket, which may remain after deletion. Remove only confirmed lab artifacts that are no longer needed. Do not empty or delete a shared SAM bucket. Keep account-level budgets that monitor shared costs.
4. Once billing data has refreshed, check **Billing and Cost Management → Cost Explorer** by date, region, and service. Charges incurred before cleanup may still appear.

**Expected result:** the lab frontend, if kept, still supports guest play; the sandbox backend is gone. If you retain the DynamoDB table, record its name separately because it continues to exist outside the stack and may incur charges.

References: [Delete a CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-delete-stack.html) · [Retain deletion policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html) · [Vercel environment variables](https://vercel.com/docs/environment-variables/managing-environment-variables).
