import boto3

sns = boto3.client('sns')
topic_arn = 'arn:aws:sns:us-east-1:123456789012:PipelineAlerts'

message = "SnapLogic pipeline failed. Check logs and data integrity."
subject = "Pipeline Failure Alert"

sns.publish(
    TopicArn=topic_arn,
    Message=message,
    Subject=subject
)

print("Alert sent via SNS")