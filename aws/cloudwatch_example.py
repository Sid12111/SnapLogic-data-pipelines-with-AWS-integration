import boto3
import time

cloudwatch = boto3.client('cloudwatch')
namespace = 'SnapLogicPipelines'

# Publish custom metric
cloudwatch.put_metric_data(
    Namespace=namespace,
    MetricData=[
        {
            'MetricName': 'PipelineExecutionTime',
            'Timestamp': time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            'Value': 12.5,
            'Unit': 'Seconds'
        },
    ]
)
print("Custom metric sent to CloudWatch")