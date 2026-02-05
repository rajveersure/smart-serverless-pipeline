import json
import boto3
from datetime import datetime

# DynamoDB setup
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')
table = dynamodb.Table('SmartAutomationResults')

def lambda_handler(event, context):
    # Get uploaded file info from S3 event
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    # Save file info to DynamoDB
    table.put_item(
        Item={
            'FileName': key,
            'Bucket': bucket,
            'ProcessedTime': datetime.utcnow().isoformat(),
            'Status': 'Processed'
        }
    )

    print(f"Processed file {key} from bucket {bucket}")

    return {
        'statusCode': 200,
        'body': json.dumps('Success')
    }
