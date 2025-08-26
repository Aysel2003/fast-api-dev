from passlib.context import CryptContext

pwd_context = CryptContext(schemes = ["bcrypt"], deprecated = "auto") ## for password hashing in the user table

def hash(password: str):
    return pwd_context.hash(password)


## so this is for converting attempted password to the hashed version and compare it with the original
def verify(plain_password, hased_password):
    return pwd_context.verify(plain_password, hased_password)


