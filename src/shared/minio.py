import os
import io
import boto3
from botocore.exceptions import ClientError
from botocore.config import Config
from fastapi.responses import StreamingResponse
import uuid
from datetime import datetime, UTC
import mimetypes

MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "minio:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "djasserdz2005")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "djasserdz2005")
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

def upload_to_minio(file, bucket_name, user_id=None):
    try:
        if not file:
            return None

        extension = os.path.splitext(file.filename)[1] if hasattr(file, 'filename') and file.filename else ''
        file_uuid = str(uuid.uuid4())
        
        if user_id:
            current_date = datetime.now(UTC).strftime("%Y-%m-%d")
            # New format: user_id/date/video_id/original/video.extension
            object_name = f"{user_id}/{current_date}/{file_uuid}/original/video{extension}"
        else:
            object_name = f"{file_uuid}{extension}"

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
            media_type=response.get("ContentType", "image/jpeg")
        )

    except ClientError as e:
        print(f"MinIO ClientError: {e}")
        return None
    except Exception as e:
        print(f"Error streaming from minio: {e}")
        return None

def delete_from_minio(bucket_name: str, object_name: str):
    """Delete a file from MinIO"""
    try:
        # Handle both old format (filename only) and new format (channels/user_id/date/filename)
        if object_name.startswith(f"{bucket_name}/"):
            key = object_name
        else:
            key = f"{bucket_name}/{object_name}"

        s3.delete_object(
            Bucket=bucket_name,
            Key=key
        )
        return True
    except ClientError as e:
        print(f"MinIO ClientError: {e}")
        return False
    except Exception as e:
        print(f"Error deleting from minio: {e}")
        return False

def generate_presigned_url(bucket_name: str, object_name: str, expiration: int = 3600):
    """Generate a presigned URL for uploading a file to MinIO"""
    try:
        # Use external endpoint for presigned URLs (accessible from browser)
        external_endpoint = os.getenv("MINIO_EXTERNAL_ENDPOINT")
        
        print(f"Generating presigned URL for bucket: {bucket_name}, object: {object_name}")
        print(f"Using external endpoint: {external_endpoint}")
        print(f"Access Key: {MINIO_ACCESS_KEY}")
        
        # Create a new S3 client with external endpoint for presigned URLs
        s3_external = boto3.client(
            "s3",
            endpoint_url=f"http://{external_endpoint}",
            aws_access_key_id=MINIO_ACCESS_KEY,
            aws_secret_access_key=MINIO_SECRET_KEY,
            region_name="us-east-1",
            config=Config(signature_version='s3v4')
        )
        
        url = s3_external.generate_presigned_url(
            'put_object',
            Params={
                'Bucket': bucket_name,
                'Key': object_name,
                'ContentType': 'video/mp4'  # Specify content type for presigned URL
            },
            ExpiresIn=expiration
        )
        
        print(f"Generated presigned URL: {url}")
        return url
    except ClientError as e:
        print(f"MinIO ClientError: {e}")
        return None
    except Exception as e:
        print(f"Error generating presigned URL: {e}")
        return None

def verify_object_exists(bucket_name: str, object_name: str):
    """Verify if an object exists in MinIO"""
    try:
        s3.head_object(
            Bucket=bucket_name,
            Key=object_name
        )
        return True
    except ClientError as e:
        if e.response['Error']['Code'] == '404':
            return False
        print(f"MinIO ClientError: {e}")
        return False
    except Exception as e:
        print(f"Error verifying object existence: {e}")
        return False

from pathlib import Path

def download_from_minio(filename: str, bucket_name: str, destination: str | Path):
    try:
        s3.download_file(
            Bucket=bucket_name,
            Key=filename,
            Filename=str(destination),
        )
    except ClientError as e:
        print(f"MinIO ClientError downloading {filename}: {e}")
        raise

def upload_file_to_minio(file_path: str | Path, bucket_name: str, user_id=None):
    file_path = Path(file_path)

    extension = file_path.suffix
    file_uuid = str(uuid.uuid4())

    if user_id:
        current_date = datetime.now(UTC).strftime("%Y-%m-%d")
        # New format: user_id/date/video_id/original/video.extension
        object_name = f"{user_id}/{current_date}/{file_uuid}/original/video{extension}"
    else:
        object_name = f"{file_uuid}{extension}"

    content_type = (
        mimetypes.guess_type(file_path)[0]
        or "application/octet-stream"
    )

    with open(file_path, "rb") as f:
        s3.upload_fileobj(
            f,
            bucket_name,
            object_name,
            ExtraArgs={
                "ContentType": content_type
            }
        )

    return object_name

