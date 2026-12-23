
import os
import boto3
from datetime import date, datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))
DEADLINES = {"Project submission": "2027-01-10"}

TASKS = [
    "Study 2 hours, then update GitHub README",
    "Study 2 hours, then work on portfolio",
    "Revise AWS Lambda and SNS",
    "Practice Python for 30 minutes",
    "Make one Power BI chart",
]
QUESTIONS = [
    ("What is AWS Lambda?", "Runs code without managing servers."),
    ("What is SNS?", "A service that sends notifications."),
    ("What is IAM?", "It controls who can do what in AWS."),
    ("What is S3?", "Object storage for files."),
]

def lambda_handler(event, context):
    today = datetime.now(IST).date()
    n = today.toordinal()      # roj navin number
    question, answer = QUESTIONS[n % len(QUESTIONS)]
    lines = [f"Today's task: {TASKS[n % len(TASKS)]}", ""]
    for name, due in DEADLINES.items():
        days = (date.fromisoformat(due) - today).days
        if days >= 0:
            lines.append(f"{name}: {days} days left")
    lines += ["", f"Question: {question}", "", "Think first!", "", "", f"Answer: {answer}"]
    boto3.client("sns").publish(
        TopicArn=os.environ["TOPIC_ARN"],
        Subject="Daily Study Buddy",
        Message="\n".join(lines),
    )
    return {"sent": lines}
