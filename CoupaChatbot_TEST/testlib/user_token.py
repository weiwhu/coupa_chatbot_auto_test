import jwt
import datetime
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA
import base64
import json
from testbase.conf import settings

_PUBLIC_KEY = settings.get("PUBLIC_KEY")
_ISSUER = settings.get("ISSUER")
_SECRET_KEY = settings.get("SECRET_KEY")
_COUPA_USER_CONTEXT = settings.get("COUPA_USER_CONTEXT")

def encrypt_user_context(data: dict, public_key: str) -> str:
    key = RSA.importKey(public_key)
    cipher = PKCS1_OAEP.new(key)
    encrypted_data = cipher.encrypt(json.dumps(data).encode())
    return base64.b64encode(encrypted_data).decode()


def generate_jwt(context: str, issuer: str, secret_key: str) -> str:
    payload = {
        "context": context,
        "iss": issuer,
        "exp": datetime.datetime.now(datetime.UTC) + datetime.timedelta(hours=0.5)
    }
    return jwt.encode(payload, secret_key, algorithm="HS256")




encrypted_context = encrypt_user_context(_COUPA_USER_CONTEXT, _PUBLIC_KEY)
_jwt_token = generate_jwt(encrypted_context, _ISSUER, _SECRET_KEY)

print(_jwt_token)