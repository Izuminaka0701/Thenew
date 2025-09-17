import hashlib, uuid
from pathlib import Path

def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def file_sha256_hex(path: str) -> str:
    return sha256_hex(Path(path).read_bytes())

def gen_id(prefix="C") -> str:
    return f"{prefix}-{uuid.uuid4().hex[:12]}"
