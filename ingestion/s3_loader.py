from services.s3_manager import s3_client
from config.settings import S3_BUCKET_NAME
import os


def list_files():
    response = s3_client.list_objects_v2(
        Bucket=S3_BUCKET_NAME
    )

    return [obj["Key"] for obj in response.get("Contents", [])]


def download_file(file_key):

    os.makedirs("downloads", exist_ok=True)

    local_path = f"downloads/{file_key}"

    s3_client.download_file(
        S3_BUCKET_NAME,
        file_key,
        local_path
    )

    return local_path