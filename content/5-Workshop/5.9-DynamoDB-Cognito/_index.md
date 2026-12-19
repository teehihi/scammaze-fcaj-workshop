---
title: "Cognito and DynamoDB"
weight: 9
chapter: false
pre: " <b> 5.9. </b> "
---

1. **Amazon Cognito → User pools → [CognitoPool] → Applications → App clients → [CognitoClientId] → Login pages**. In the app client's login settings, inspect callback URLs, sign-out URLs, OAuth grant types and custom scopes. If labels differ in your console, use the client ID from the stack output; do not create a replacement client just to find the screen.
2. For this demo, both callback and sign-out lists contain **http://localhost:5175/** and **https://scammaze-fcaj-demo.vercel.app/**, with trailing slashes. Replace the hostname only for your own stack. Confirm **Authorization code grant**, **scammaze-save/progress** and a public app client **without a client secret**. The user-pool domain matches **CognitoDomain**; the browser starts PKCE S256 and uses a state value after the game sign-in button is clicked.
3. Return to the pool → **Users → Create user**. Enter a lab email you are authorized to use. Under **Invitation message**, choose **Don't send an invitation** for a test account you control. Choose **Create a password** and enter a temporary password with 12 or more characters, including upper/lowercase, a number, and a symbol. Mark email verified only if authorized and that address is controlled. Choose **Create user**.
4. Repeat for user B with a distinct test identity. On first login Cognito may require the temporary password to be changed. Do not capture the password page or allow self-registration for the lab.

**Expected:** a code-grant public client with the right callbacks and two distinct controlled users.

**Screenshot 04 — 04-cognito-login-settings.png:** grant, scope, callbacks. **Evidence pending.**

**Screenshot 05 — 05-cognito-test-users.png:** two user rows with mail/usernames redacted. **Evidence pending.**

[AWS Cognito user creation](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-create-user-accounts.html) · [App client settings](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html).

## Verify DynamoDB

**DynamoDB → Tables → [SaveTable] → Overview:** Active, partition key **sub** (String), **On-demand**. **Explore table items** may be used to confirm that the game wrote an item, but do not create an item by hand or capture save payloads and identifiers.

**Screenshot 10 — 10-dynamodb-table.png:** table status, partition key and capacity mode, no item payload. **Evidence pending.**
