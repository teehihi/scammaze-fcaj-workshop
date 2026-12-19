# SCAMMAZE V2 architecture — drawing brief

The project team draws the architecture in [draw.io](https://app.diagrams.net/) using [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/). This brief identifies what to draw; it is not the architecture file for submission.

## Boundaries and components

- [ ] Outside AWS: player browser with the 3D game and local storage, and Vercel serving the web game.
- [ ] AWS account boundary, **Asia Pacific (Singapore), ap-southeast-1**: Cognito user pool and public browser app client, API Gateway HTTP API with JWT authorizer, Lambda, DynamoDB, and CloudWatch.
- [ ] Separate deployment path: AWS SAM/CloudFormation deploys the stack; a private S3 bucket holds the deployment package. No CloudFront, S3 game origin, or other unimplemented service on the runtime path.

## Draw and label the data flow

1. **Browser → Vercel**: HTTPS for HTML, game bundles and assets.
2. **Browser ↔ Cognito**: Hosted UI, authorization code + PKCE, scoped access token to the browser.
3. **Browser ↔ API Gateway**: HTTPS requests on **/v1/save**, JWT/scope validation, exact CORS origins.
4. **API Gateway → Lambda ↔ DynamoDB**: use verified subject as partition key; one slot per account and revision check before changes.
5. **Lambda → CloudWatch**: logs with seven-day retention; do not depict player data as log content.
6. **Game ↔ local storage**: guest mode and local checkpoint fallback; this path does not require AWS.

## Export and check

- [ ] Check that the diagram matches the [published Workshop](https://teehihi.github.io/scammaze-fcaj-workshop/vi/5-workshop/) and the actual demo flow.
- [ ] Use separate line styles for runtime traffic and deployment. Keep identifiers, credentials, and player data out of the drawing.
- [ ] Export via **File → Export as → XML** and reopen the XML in draw.io to ensure it remains editable. Submit the XML separately from the Markdown summary.
