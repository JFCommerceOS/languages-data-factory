import hashlib


def sha256_fileobj(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()
