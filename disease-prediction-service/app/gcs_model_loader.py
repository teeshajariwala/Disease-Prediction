# app/gcs_model_loader.py
import os
from google.cloud import storage

def ensure_model_local(bucket_name, remote_blob_path, local_path):
    """
    If local_path exists return it.
    Otherwise download from GCS bucket_name/remote_blob_path -> local_path.
    """
    if os.path.exists(local_path):
        return local_path

    # Only import google.cloud when used
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(remote_blob_path)
    os.makedirs(os.path.dirname(local_path), exist_ok=True)
    blob.download_to_filename(local_path)
    return local_path
