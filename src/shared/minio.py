import os
import io
import boto3
from botocore.exceptions import ClientError
from fastapi.responses import StreamingResponse
import uuid

MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "minio:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY","djasserdz2005")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY","djasserdz2005")
s3 = boto3.client(
    "s3",
    endpoint_url=f"http://{MINIO_ENDPOINT}",
    aws_access_key_id=MINIO_ACCESS_KEY,
    aws_secret_access_key=MINIO_SECRET_KEY,
    region_name="us-east-1"
)
def create_bucket(bucket_name):
    try:
        s3.head_bucket(Bucket=bucket_name)
    except ClientError:
        s3.create_bucket(Bucket=bucket_name)
def upload_to_minio(file, bucket_name):
    try:
        if not file:
            return None

        # Ensure bucket exists
        create_bucket(bucket_name)

        extension = os.path.splitext(file.filename)[1] if hasattr(file, 'filename') and file.filename else ''
        object_name = f"{uuid.uuid4()}{extension}"

        file.file.seek(0)

        s3.upload_fileobj(
            file.file,
            bucket_name,
            object_name,
            ExtraArgs={
                "ContentType": file.content_type if hasattr(file, 'content_type') else 'application/octet-stream'
            }
        )

        return object_name

    except ClientError as e:
        print(f"MinIO ClientError: {e}")
        return None
    except Exception as e:
        print(f"Error uploading to minio: {e}")
        return None




def stream_from_minio(bucket_name: str, object_name: str):
    try:
        response = s3.get_object(
            Bucket=bucket_name,
            Key=object_name
        )

        return StreamingResponse(
            response["Body"],
            media_type=response["ContentType"]
        )

    except ClientError as e:
        print(e)
        return None

