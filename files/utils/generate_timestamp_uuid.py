from time import time
from uuid import uuid4


def generate_timestamp_uuid() -> str:
    random_timestamp = str(time() * 1000).split(".")[0]
    return str(uuid4()) + random_timestamp
