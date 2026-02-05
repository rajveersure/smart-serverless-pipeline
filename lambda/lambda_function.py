import json
import boto3
from datetime import datetime

s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')

TABLE_NAME = 'LogAnalysisResults'

def lambda_handler(event, context):
    print("Event received:", json.dumps(event))

    record = event['Records'][0]
    bucket = record['s3']['bucket']['name']
    key = record['s3']['object']['key']

    file_id = f"{bucket}/{key}"

    try:
        response = s3.get_object(Bucket=bucket, Key=key)
        content = response['Body'].read().decode('utf-8')

        error_count = 0
        warn_count = 0
        info_count = 0

        for line in content.splitlines():
            if "ERROR" in line:
                error_count += 1
            elif "WARN" in line:
                warn_count += 1
            elif "INFO" in line:
                info_count += 1

        status = "FAILED" if error_count > 0 else "SUCCESS"

        table = dynamodb.Table(TABLE_NAME)
        table.put_item(
            Item={
                "fileId": file_id,
                "bucket": bucket,
                "key": key,
                "errorCount": error_count,
                "warnCount": warn_count,
                "infoCount": info_count,
                "status": status,
                "processedAt": datetime.utcnow().isoformat()
            }
        )

        print("Log analysis completed", {
            "fileId": file_id,
            "status": status
        })

        return {
            "statusCode": 200,
            "body": "Log analysis successful"
        }

    except Exception as e:
        print("Log analysis failed:", str(e))
        raise e  # triggers CloudWatch alarm
