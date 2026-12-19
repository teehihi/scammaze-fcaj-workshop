---
title: "Cognito and DynamoDB"
weight: 9
chapter: false
pre: " <b> 5.9. </b> "
---

1. **Amazon Cognito → User pools → [CognitoPool] → Applications → App clients → [CognitoClientId] → Login pages**. In the app client's login settings, inspect callback URLs, sign-out URLs, OAuth grant types and custom scopes. If labels differ in your console, use the client ID from the stack output; do not create a replacement client just to find the screen.
2. For this demo, both callback and sign-out lists contain **http://localhost:5174/** and **https://scammaze-fcaj-demo.vercel.app/**, with trailing slashes. Replace the hostname only for your own stack. Confirm **Authorization code grant**, **scammaze-save/progress** and a public app client **without a client secret**. The user-pool domain matches **CognitoDomain**; the browser starts PKCE S256 and uses a state value after the game sign-in button is clicked.
{{< figure src="images/workshop/05-cognito-urls.png" alt="Callback and sign-out URLs in the Cognito app client." caption="Callback and sign-out URLs in the Cognito app client." >}}

{{< figure src="images/workshop/06-cognito-grant.png" alt="Cognito uses the authorization code grant and scammaze-save/progress scope." caption="Cognito uses the authorization code grant and scammaze-save/progress scope." >}}

### Sign up on the public demo

1. Open the [game demo](https://scammaze-fcaj-demo.vercel.app/), choose **Sign in for cloud saves**, then choose **Sign up** on the Cognito page.
2. Enter an email address you control. Use a separate account for each test identity and a password with at least 12 characters including upper- and lowercase letters, a number, and a symbol.
3. Enter the confirmation code sent by Cognito to the email address, confirm, and sign in. Wait for the game home menu to return, then open **Cloud save** in the bottom-right. If the code does not arrive, check spam and let the built-in email throttle reset before requesting another.

This dedicated public demo allows email-verified self-registration. New sandbox deployments keep **AllowPublicSignUp=false**. Enable it only when approved for your sandbox during [AWS deployment](../5.6-aws-preparation/). Verify the setting under **Cognito → User pools → [CognitoPool] → Sign-up → Self-service sign-up**. Cognito's default email delivery has a daily limit; this lab is not evidence of production-volume delivery ([AWS email configuration](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-email.html)).

{{< figure-row >}}
{{< figure src="images/workshop/login-page.png" alt="The SCAMMAZE Cognito sign-in page links to Sign up." caption="The SCAMMAZE Cognito sign-in page links to Sign up." >}}

{{< figure src="images/workshop/otp.png" alt="The account confirmation screen asks for an email verification code." caption="The account confirmation screen asks for an email verification code." >}}
{{< /figure-row >}}

### Create controlled users in a private sandbox

1. Return to the pool → **Users → Create user**. Enter a lab email you are authorized to use. Under **Invitation message**, choose **Don't send an invitation** for a test account you control. Choose **Create a password** and enter a temporary password with 12 or more characters, including upper/lowercase, a number, and a symbol. Mark email verified only if authorized and that address is controlled. Choose **Create user**.
2. Repeat for user B with a distinct test identity. On first login Cognito may require the temporary password to be changed.

**Expected:** a code-grant public client with the right callbacks and two distinct controlled users.

[AWS Cognito user creation](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-create-user-accounts.html) · [App client settings](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html).

## Verify DynamoDB

**DynamoDB → Tables → [SaveTable] → Overview:** Active, partition key **sub** (String), **On-demand**. **Explore table items** may be used to confirm that the game wrote an item, but do not create an item by hand.

{{< figure src="images/workshop/12-dynamodb-table.png" alt="The DynamoDB table is active with a sub partition key and On-demand capacity." caption="The DynamoDB table is active with a sub partition key and On-demand capacity." >}}
