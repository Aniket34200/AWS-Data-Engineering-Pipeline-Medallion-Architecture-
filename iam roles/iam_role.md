# IAM Role: e-commerce-glue-permissions

## Description
IAM role used by AWS Glue to execute ETL jobs with required permissions.

---

## Attached Policies

### AWS Managed Policy
- AWSGlueServiceRole

---

### Inline Policies

#### 1. e-commerce-passrole
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "iam:PassRole",
      "Resource": "arn:aws:iam::<account-id>:role/e-commerce-glue-permissions"
    }
  ]
}
```

#### 2. glue-access-S3-specific
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "S3Access",
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:ListBucket",
                "s3:PutObject"
            ],
            "Resource": [
                "arn:aws:s3:::e-commerce-bronze-dev",
                "arn:aws:s3:::e-commerce-bronze-dev/*",
                "arn:aws:s3:::e-commerce-silver-dev",
                "arn:aws:s3:::e-commerce-silver-dev/*",
                "arn:aws:s3:::e-commerce-gold-dev",
                "arn:aws:s3:::e-commerce-gold-dev/*"
            ]
        },
        {
            "Sid": "GlueAccess",
            "Effect": "Allow",
            "Action": [
                "glue:CreateDatabase",
                "glue:GetDatabase",
                "glue:GetDatabases",
                "glue:CreateTable",
                "glue:UpdateTable",
                "glue:GetTable",
                "glue:GetTables",
                "glue:GetPartitions",
                "glue:BatchCreatePartition",
                "glue:UpdatePartition"
            ],
            "Resource": "*"
        },
        {
            "Sid": "CloudWatchLogsAccess",
            "Effect": "Allow",
            "Action": [
                "logs:CreateLogGroup",
                "logs:CreateLogStream",
                "logs:PutLogEvents"
            ],
            "Resource": "*"
        }
    ]
}
```