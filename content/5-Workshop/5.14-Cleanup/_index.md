---
title: "Resource Clean-up"
weight: 14
chapter: false
pre: " <b> 5.14. </b> "
---

{{% notice warning %}}
**PLANNED** — This lab describes the intended AWS implementation. Record observed results after deployment.
{{% /notice %}}


## Planned teardown order

1. Verify account, Region, project tags and stack ownership against the actual inventory. Confirm what must be retained with the lab owner and save approved sanitized evidence.
2. Disable test traffic and sign-in entry points. If CloudFront is managed separately, disable it and wait for the change to propagate before deletion. Remove OAC only once it is detached.
3. If the disposable S3 bucket must be emptied, review versions, delete markers, and incomplete uploads. Preserve artifacts according to the retention decision. Review DynamoDB backups and exported data before deleting the table.
4. Delete the appropriate SAM/CloudFormation stacks in dependency order. A stack’s retention policy can leave resources behind. Reconcile retained or independent buckets, log groups, alarms, identity, roles and budgets with the inventory.
5. Verify deletion status and inspect the resulting resource list in all relevant Regions and global services. Recheck billing after usage is reported.

[EVIDENCE REQUIRED: Approved retention list, deletion result, residual resource inventory and billing follow-up]

Update this sequence against actual infrastructure before execution. See [SAM CLI delete](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-delete.html).
