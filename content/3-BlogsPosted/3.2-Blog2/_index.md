---
title: "Hosting a 3D Web Application Using Amazon S3 and CloudFront"
weight: 2
chapter: false
pre: " <b> 3.2. </b> "
menuTitle: "Blog 2"
---

{{% notice warning %}}
Status: Draft — Not yet published
{{% /notice %}}

- Publication URL — [EVIDENCE REQUIRED: Article link]
- Publication date — [EVIDENCE REQUIRED: Date published]
- AWS Study Group link — [EVIDENCE REQUIRED: Group post URL]
- Screenshot evidence — [EVIDENCE REQUIRED: Approved publication capture]


## Introduction and problem

The SCAMMAZE game ships JavaScript, textures, 3D models and audio. Large first downloads and stale entry HTML can increase load times or pair a page with the wrong release. The game recognizes routes such as `/khupho`, so direct navigation and reloads need a deliberate hosting rule.

## Technical concepts and proposed architecture

**PLANNED.** Build the game with Vite and stage the output at the root of a dedicated CloudFront distribution. Use a private S3 bucket REST origin with signed Origin Access Control. CloudFront serves compressed eligible responses and caches immutable hashed bundles. Give entry HTML a short cache lifetime and choose lifetimes for models or audio according to their versioning policy.

## Implementation, security and cost

Test a route-aware rewrite for known page routes so they receive `index.html`. Keep missing model, audio and script requests distinguishable from successful HTML responses. Upload new assets before switching the entry point. Keep previous assets available during rollback and verify MIME types and cache headers. Block public S3 access and require HTTPS at the viewer edge.

Estimate transferred bytes per session, cache hit ratio, S3 requests, and distribution request charges. Repeated loads should reuse cached assets. Verify the cost and cache impact of invalidation and release rollback before choosing a policy.

## Learning outcomes

A reader should be able to distinguish a page route from a static object, explain why OAC uses the S3 REST origin, and verify cache behavior on an actual release.

## References

- [Game Vite configuration](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/vite.config.ts)
- [CloudFront OAC](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html)
- [CloudFront pricing](https://aws.amazon.com/cloudfront/pricing/)
