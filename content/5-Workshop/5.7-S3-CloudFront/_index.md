---
title: "Hosting with S3 and CloudFront"
weight: 7
chapter: false
pre: " <b> 5.7. </b> "
---

{{% notice warning %}}
**PLANNED** — This lab describes the intended AWS implementation. Record observed results after deployment.
{{% /notice %}}


| Step | Planned procedure | Evidence to capture |
| --- | --- | --- |
| 1. Build | Build the game and inspect `apps/game/dist`. Record revision, object sizes and MIME types. | [EVIDENCE REQUIRED: Build manifest] |
| 2. Create origin | Enable S3 Block Public Access. Use an S3 REST origin and signed CloudFront OAC. Scope the bucket policy to the distribution. | [EVIDENCE REQUIRED: Redacted OAC and access settings] |
| 3. Configure delivery | Set HTTPS and cache policies. Serve the app at the origin root, and rewrite known SPA page routes to `index.html` while preserving errors for missing assets. | [EVIDENCE REQUIRED: Distribution settings and refresh of a known route] |
| 4. Publish | Upload versioned assets first and HTML last. Use long caching for hashed files and short caching for entry HTML. Keep previous assets for a recovery window. | [EVIDENCE REQUIRED: Release output, headers and rollback check] |
| 5. Verify | Open the distribution, check model/audio loads, and confirm direct anonymous S3 reads fail. Check a missing object separately. | [EVIDENCE REQUIRED: HTTPS URL, asset requests and denied direct read] |

This lab concerns AWS game hosting. The internship report has its own GitHub Pages workflow. See the [CloudFront origin access guide](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html).
