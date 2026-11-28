# Worker for SQS queues (worker, catalog, tracking)
import boto3
import json
import time

sqs = boto3.client('sqs', region_name='us-east-1')

def process_message(message):
    body = json.loads(message['Body'])
    print(f"Processing: {body}")
    # Business logic here
    return True

def poll_queue(queue_url):
    while True:
        response = sqs.receive_message(
            QueueUrl=queue_url,
            MaxNumberOfMessages=10,
            WaitTimeSeconds=20
        )
        for msg in response.get('Messages', []):
            if process_message(msg):
                sqs.delete_message(
                    QueueUrl=queue_url,
                    ReceiptHandle=msg['ReceiptHandle']
                )
        time.sleep(1)

if __name__ == "__main__":
    poll_queue("https://sqs.us-east-1.amazonaws.com/123456789/worker-queue")
