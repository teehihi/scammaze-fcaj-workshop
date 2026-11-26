# Owner-authored draw.io checklist

Use [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/) and draw the design yourself. Show the current local architecture separately from the proposed AWS environment, or mark each with an explicit status. Save an editable draw.io file and a readable export after reconciling the drawing with the lab.

## Components and boundaries

- [ ] Public browser boundary containing the React/Three.js game, narrative engine, and local storage. Show the landing portal where it helps explain the flow.
- [ ] AWS account and selected Region, distinguishing CloudFront edge delivery from regional resources.
- [ ] CloudFront, private Amazon S3 REST origin, Origin Access Control, and private bucket policy scoped to the distribution.
- [ ] Amazon Cognito user pool and browser app client, API Gateway HTTP API with a JWT authorizer, Lambda and DynamoDB.
- [ ] IAM deployment and runtime permissions, CloudWatch logs/metrics/alarms, and AWS Budgets. Show AWS SAM as deployment tooling outside the runtime request path.

## Labeled connections

- [ ] Browser → CloudFront over HTTPS → private S3 read on cache miss, using CloudFront OAC.
- [ ] Browser ↔ Cognito hosted sign-in and redirect with authorization code and PKCE. Label access-token use at the API boundary.
- [ ] Browser → API Gateway → Lambda → DynamoDB. Label access-token scope, owner derived from verified claims, conditional writes and save response.
- [ ] Local decision and save path that remains available to guests. Label analytics as optional and mark the allowed milestone flow and consent boundary if included.
- [ ] App and service metrics → CloudWatch alarms, and billing data → AWS Budgets alerts. Give management operations and runtime data flows distinct arrow styles.

## Review and evidence

- [ ] Review each service, trust boundary, encryption point, failure path and least-privilege relationship.
- [ ] Verify the delivered demo against the diagram and explain each connection during assessment.
- [ ] [EVIDENCE REQUIRED: Owner-authored draw.io file and export]
- [ ] [EVIDENCE REQUIRED: Implemented stack revision and supporting demo]
