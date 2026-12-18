import crypt
from hashlib import pbkdf2_hmac
import secrets

salt = secrets.token_bytes(16)
hash = pbkdf2_hmac('sha256', password, salt=salt, 100000)
