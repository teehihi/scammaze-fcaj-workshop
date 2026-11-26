---
title: "Week 5 Worklog"
weight: 5
chapter: false
pre: " <b> 1.5. </b> "
---

**Date range** 26 October–1 November 2026

## Goals

Build and test an event-driven image processing lab and attend FCAJ Community Day.

## Technologies studied

S3 Event Notifications, Lambda, IAM and CloudWatch.

## Daily activities

| Date | Activity recorded |
| --- | --- |
| 2026-10-26 | Designed the S3-to-Lambda workflow, permissions and sample cases. |
| 2026-10-27 | Tested Lambda image processing and checked that output objects could be retrieved. |
| 2026-10-28 | Configured S3 upload notifications and investigated duplicate or recursive invocations. |
| 2026-10-29 | Tested valid and invalid images, then reviewed CloudWatch logs, IAM and timeout settings. |
| 2026-10-30 | Reviewed the lab architecture and cost and recorded cleanup of temporary resources. |
| 2026-10-31 | Attended First Cloud AI Journey Community Day and reviewed AWS learning resources, Lambda and SQS. |

## Results and lessons

Reviewed how filtering input and output events can avoid repeated triggers. The lab notes document cleanup. There is a separate event report for Community Day.

## Evidence and references

Daily Worklog and the internship journal are the sources for this entry. Activities involving AWS resources refer to practice labs.

- [S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html)
- [Lambda with Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html)
