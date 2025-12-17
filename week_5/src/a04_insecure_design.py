# Vulnerable code
'''
import hashlib

def hash_password(password):
    return hashlib.sha1(password.encode()).hexdigest()
'''

# Fixed code 

import bcrypt

def hash_password_secure(password: str) -> str:
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")

def verify_password(password: str, stored_hash: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), stored_hash.encode("utf-8"))
