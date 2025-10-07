import boto3

s3 = boto3.client('s3')
bucket_name = 'your-bucket-name'
file_name = 'sample_data.csv'

# Upload file to S3
s3.upload_file(file_name, bucket_name, file_name)
print(f"{file_name} uploaded to {bucket_name}")

# Download file from S3
s3.download_file(bucket_name, file_name, f"downloaded_{file_name}")
print(f"{file_name} downloaded from {bucket_name}")