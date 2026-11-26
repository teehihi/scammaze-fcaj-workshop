---
title: "AWS Infrastructure Preparation"
weight: 6
chapter: false
pre: " <b> 5.6. </b> "
---

{{% notice warning %}}
**PLANNED** — This lab describes the intended AWS implementation. Record observed results after deployment.
{{% /notice %}}


1. Confirm the authorized account, role, environment name and Region. Record redacted account/Region evidence and decide resource tags, ownership, and retention.
2. Rebuild the pricing estimate for the selected Region and approve deployment limits. Set actual/forecast budget alerts and confirm the recipient.
3. In the separate SCAMMAZE project, prepare a SAM change set for the API, handlers, data and observability. Decide whether to manage edge delivery and identity in the same or linked stacks. Review the change set and least-privilege deployment and execution roles before deployment.
4. Record stack outputs for the verified frontend origin, API stage and client identifier. Configure exact callback and logout URLs. Keep private values and credentials outside version control.
5. Write the teardown inventory before the first deployment, including any resources outside stack ownership and any intentionally retained data.

[EVIDENCE REQUIRED: Approved role and Region, SAM revision, reviewed change set, budget alert configuration]

See [AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html) and [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html).
