from argon2 import PasswordHasher

password_hasher = PasswordHasher()

def hash_password(password:str) -> str:
    return password_hasher.hash(password)

def verify_password(password:str,hased_passsword:str) -> bool:
    try:
        return password_hasher.verify(hased_passsword,password)
    except Exception:
        return False 

