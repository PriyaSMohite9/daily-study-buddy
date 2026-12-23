# Daily Study Buddy

A serverless app that emails me a daily study task, an interview question and upcoming deadlines.

## How it works
EventBridge Scheduler → AWS Lambda (Python) → Amazon SNS → Email

## Features
- A study task that rotates every day
- One interview question with its answer
- Days left for each deadline

## Setup
1. Create an SNS topic and confirm an email subscription.
2. Create a Python Lambda function with `lambda_function.py`.
3. Add the environment variable `TOPIC_ARN`.
4. Allow the Lambda role to use `sns:Publish` on that topic only.
5. Create a daily schedule in EventBridge Scheduler.

## What I learned
Connecting AWS services, environment variables and IAM permissions.
