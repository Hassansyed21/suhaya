"""Private S3-compatible object storage for medical records.

The bucket must be private. Uploads are short-lived, content-type and size
bound, and quarantined after upload. This module never creates public URLs.
"""
import os
from functools import lru_cache

import boto3
from botocore.config import Config
from fastapi import HTTPException


MAX_RECORD_BYTES = 10 * 1024 * 1024
ALLOWED_TYPES = {
    ".pdf": ("application/pdf", b"%PDF-"),
    ".jpg": ("image/jpeg", b"\xff\xd8\xff"),
    ".jpeg": ("image/jpeg", b"\xff\xd8\xff"),
    ".png": ("image/png", b"\x89PNG\r\n\x1a\n"),
}


@lru_cache(maxsize=1)
def storage_client():
    required = ("S3_BUCKET", "S3_ACCESS_KEY_ID", "S3_SECRET_ACCESS_KEY")
    if any(not os.getenv(name) for name in required):
        raise HTTPException(503, "Private record storage is not configured.")
    return boto3.client(
        "s3",
        endpoint_url=os.getenv("S3_ENDPOINT_URL") or None,
        region_name=os.getenv("S3_REGION", "auto"),
        aws_access_key_id=os.environ["S3_ACCESS_KEY_ID"],
        aws_secret_access_key=os.environ["S3_SECRET_ACCESS_KEY"],
        config=Config(signature_version="s3v4"),
    )


def bucket_name() -> str:
    return os.environ["S3_BUCKET"]


def validate_upload(filename: str, content_type: str, size_bytes: int) -> tuple[str, bytes]:
    import pathlib
    suffix = pathlib.Path(filename).suffix.lower()
    expected = ALLOWED_TYPES.get(suffix)
    if expected is None or expected[0] != content_type:
        raise HTTPException(415, "Only matching PDF, JPEG and PNG files are accepted.")
    if size_bytes < 1 or size_bytes > MAX_RECORD_BYTES:
        raise HTTPException(413, "File size must be between 1 byte and 10 MB.")
    return suffix, expected[1]


def create_upload_url(object_key: str, content_type: str, size_bytes: int) -> str:
    client = storage_client()
    return client.generate_presigned_url(
        "put_object",
        Params={
            "Bucket": bucket_name(),
            "Key": object_key,
            "ContentType": content_type,
            "ContentLength": size_bytes,
        },
        ExpiresIn=300,
        HttpMethod="PUT",
    )


def verify_uploaded_object(object_key: str, content_type: str, size_bytes: int, magic: bytes) -> bool:
    client = storage_client()
    head = client.head_object(Bucket=bucket_name(), Key=object_key)
    if head.get("ContentLength") != size_bytes or head.get("ContentType") != content_type:
        return False
    sample = client.get_object(Bucket=bucket_name(), Key=object_key, Range=f"bytes=0-{max(15, len(magic)-1)}")
    prefix = sample["Body"].read(32)
    return prefix.startswith(magic)


def delete_object(object_key: str) -> None:
    storage_client().delete_object(Bucket=bucket_name(), Key=object_key)
