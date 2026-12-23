"""jwt_assert.py - builds a JWT bearer assertion signed with openssl.

Usage: jwt_assert.py <consumer_key> <username> <audience> <private_key.pem>
"""
import base64
import json
import subprocess
import sys
import time

def b64(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()

def assertion(key, user, audience, pem, now=None):
    header = b64(json.dumps({"alg": "RS256"}).encode())
    claims = b64(json.dumps({
        "iss": key, "sub": user, "aud": audience,
        "exp": int(now or time.time()) + 120,
    }).encode())
    signing = f"{header}.{claims}".encode()
    sig = subprocess.run(["openssl", "dgst", "-sha256", "-sign", pem],
                         input=signing, capture_output=True, check=True).stdout
    return f"{header}.{claims}.{b64(sig)}"

if __name__ == "__main__":
    print(assertion(*sys.argv[1:5]))
