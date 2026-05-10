import logging
import boto3
from botocore.exceptions import ClientError
import uuid
import os
from dotenv import load_dotenv
# 加载环境变量
load_dotenv()


def create_presigned_url(object_name, expiration=3600, inline=True):
    bucket_name = "groupproject-team6-bucket"
    # Generate a presigned URL for the S3 object
    s3_client = boto3.client(
        service_name="s3",
        endpoint_url=os.getenv("OSS_URL"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name="auto",  # Must be one of: wnam, enam, weur, eeur, apac, auto
    )
    url = object_name
    parts = url.split("/")
    
    # 准备参数
    params = {
        "Bucket": bucket_name,
        "Key": url,
    }
    
    # 如果 inline=True,则设置为内联显示(用于预览);否则设置为下载
    if inline:
        params["ResponseContentDisposition"] = "inline"
    else:
        params["ResponseContentDisposition"] = f'attachment; filename="{parts[-1]}"'
    
    # 根据文件扩展名设置 Content-Type,支持常见的媒体类型
    file_ext = parts[-1].lower().split('.')[-1] if '.' in parts[-1] else ''
    content_type_map = {
        'jpg': 'image/jpeg',
        'jpeg': 'image/jpeg',
        'png': 'image/png',
        'gif': 'image/gif',
        'webp': 'image/webp',
        'svg': 'image/svg+xml',
        'pdf': 'application/pdf',
        'mp4': 'video/mp4',
        'webm': 'video/webm',
        'mp3': 'audio/mpeg',
        'wav': 'audio/wav',
        'txt': 'text/plain',
        'html': 'text/html',
        'json': 'application/json',
    }
    
    if file_ext in content_type_map:
        params["ResponseContentType"] = content_type_map[file_ext]
    
    try:
        response = s3_client.generate_presigned_url(
            "get_object",
            Params=params,
            ExpiresIn=expiration,
        )
    except ClientError as e:
        logging.error(e)
        return None

    # The response contains the presigned URL
    return response


def create_presigned_put_url(object_name, expiration=3600) -> dict:
    bucket_name = "groupproject-team6-bucket"
    # Generate a presigned S3 PUT URL
    s3_client = boto3.client(
        service_name="s3",
        endpoint_url=os.getenv("OSS_URL"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name="auto",  # Must be one of: wnam, enam, weur, eeur, apac, auto
    )
    prefix = str(uuid.uuid4())
    try:
        response = s3_client.generate_presigned_url(
            "put_object",
            Params={
                "Bucket": bucket_name,
                "Key": prefix + "/" + object_name,
            },
            ExpiresIn=expiration,
        )
    except ClientError as e:
        logging.error(e)
        return None

    # The response contains the presigned URL and required fields
    return {"file_upload_url": response, "file_name": prefix + "/" + object_name}

