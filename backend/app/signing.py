import base64, hashlib
from Crypto.PublicKey import RSA
from Crypto.Signature import pss
from Crypto.Hash import SHA256
from ecdsa import SigningKey, VerifyingKey, NIST256p

class RSASigner:
    def __init__(self, key_size=2048):
        self.key = RSA.generate(key_size)
        self.pub = self.key.publickey()

    def sign(self, payload: bytes) -> str:
        h = SHA256.new(payload)
        sig = pss.new(self.key).sign(h)
        return base64.b64encode(sig).decode()

    def verify(self, sig_b64: str, payload: bytes) -> bool:
        sig = base64.b64decode(sig_b64)
        h = SHA256.new(payload)
        try:
            pss.new(self.pub).verify(h, sig)
            return True
        except Exception:
            return False

    def export_public_pem(self): return self.pub.export_key().decode()

class ECDSASigner:
    def __init__(self): self.sk = SigningKey.generate(curve=NIST256p); self.vk = self.sk.verifying_key
    def sign(self, payload: bytes) -> str: return base64.b64encode(self.sk.sign(payload, hashfunc=hashlib.sha256)).decode()
    def verify(self, sig_b64: str, payload: bytes) -> bool:
        try: return self.vk.verify(base64.b64decode(sig_b64), payload, hashfunc=hashlib.sha256)
        except Exception: return False
    def export_public_hex(self): return self.vk.to_string().hex()

def verify_signature(algo: str, signature: str, payload: bytes, public_key: str) -> bool:
    if algo.lower().startswith("rsa"):
        key = RSA.import_key(public_key.encode())
        h = SHA256.new(payload)
        try: pss.new(key).verify(h, base64.b64decode(signature)); return True
        except: return False
    elif algo.lower().startswith("ecdsa"):
        vk = VerifyingKey.from_string(bytes.fromhex(public_key), curve=NIST256p)
        try: return vk.verify(base64.b64decode(signature), payload, hashfunc=hashlib.sha256)
        except: return False
    return False
