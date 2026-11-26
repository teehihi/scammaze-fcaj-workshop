# AWS implementation TODO

**PLANNED.** This work belongs in [SCAMMAZE](https://github.com/teehihi/scam-maze). The Hugo workshop records the design and future lab steps.

1. Confirm sandbox account, Region, IAM roles, budget alerts and retention. Refresh the Singapore pricing model with real asset sizes and revised request counts.
2. Select a staging domain or distribution URL and confirm the game route strategy. Version the hosting, API, identity, data and monitoring resources in a reviewed SAM/CloudFormation design.
3. Build and publish the game to a private S3 origin served through CloudFront OAC. Verify HTTPS, cache policy, deep links, access denial, missing assets and rollback.
4. Confirm the browser client and PKCE flow in a Cognito user pool. Define exact callbacks, sign-out behavior and scoped access tokens.
5. Implement and test HTTP API and Lambda handlers with schema validation and authenticated ownership. Confirm DynamoDB item and key design, conditional revision writes, retry and retention. Decide whether the optional analytics milestone endpoint fits the first lab.
6. Integrate the future sync UI. Demonstrate guest play, compatible checkpoint recovery and conflict resolution.
7. Verify CloudWatch alarms, log policies, throttling, account isolation, budget alert and measured costs with test traffic.
8. Write the observed lab instructions, reconcile the owner’s architecture diagram, capture demo evidence and verify teardown.
