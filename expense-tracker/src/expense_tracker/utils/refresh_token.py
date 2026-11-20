import secrets
import hashlib

def generate_refresh_token()->str:
    return secrets.token_urlsafe(64)  #Generates a secure, random token.


#This converts the original token into a fixed-length 64-character hexadecimal SHA-256 hash.
def hash_refresh_token(token:str) -> str:
    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()