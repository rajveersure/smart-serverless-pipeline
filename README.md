\# Smart Serverless Automation Pipeline



An AWS serverless project that automatically processes files uploaded to S3 using Lambda.



\## Services Used

\- Amazon S3

\- AWS Lambda

\- CloudWatch Logs \& Alarms



\## Flow

1\. File uploaded to S3 (logs/\*.log)

2\. S3 triggers Lambda

3\. Lambda analyzes logs

4\. Errors are logged to CloudWatch

5\. Alarm triggers on errors



\## Bucket

smart-automation-bucket-raj



\## Status

Log analysis pipeline implemented and tested.



