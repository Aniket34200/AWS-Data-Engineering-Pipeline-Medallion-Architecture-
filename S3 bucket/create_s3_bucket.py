import boto3

# Initialize S3 client
s3 = boto3.client('s3', region_name='ap-south-1')  # Mumbai region

# Bucket names
buckets = [
    "e-commerce-bronze-dev",
    "e-commerce-silver-dev",
    "e-commerce-gold-dev"
]

# Create buckets
for bucket in buckets:
    try:
        s3.create_bucket(
            Bucket=bucket,
            CreateBucketConfiguration={
                'LocationConstraint': 'ap-south-1'
            }
        )
        print(f"Bucket created: {bucket}")
    except Exception as e:
        print(f"Error creating {bucket}: {e}")