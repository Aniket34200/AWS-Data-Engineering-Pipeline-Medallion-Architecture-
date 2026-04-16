import boto3
import os

# Initialize S3 client
s3 = boto3.client('s3')

# Your bucket name
bucket_name = 'e-commerce-bronze-dev'

# Local folder where your CSV files are stored
local_folder = 'E:\_My Data Projects\AWS DataEngineering + DataAnalytics Project\chocolate sales\data'   

# Loop through all files in the folder
for file_name in os.listdir(local_folder):
    if file_name.endswith('.csv'):
        
        # Extract file name without extension
        file_base = file_name.split('.')[0]
        
        # Create S3 key (folder + file)
        s3_key = f"{file_base}/{file_name}"
        
        # Full local file path
        file_path = os.path.join(local_folder, file_name)
        
        try:
            # Upload file
            s3.upload_file(file_path, bucket_name, s3_key)
            print(f"Uploaded: {file_name} → s3://{bucket_name}/{s3_key}")
        
        except Exception as e:
            print(f"Error uploading {file_name}: {str(e)}")