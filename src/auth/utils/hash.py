from passlib.context import CryptContext

password_hash = CryptContext(schemes=["argon2"], deprecated="auto")


def hash_password(password: str) -> str:
    """
    Hash a plain-text password using Argon2.
    """
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    """
    Verify a plain-text password against its hash.
    """
    return password_hash.verify(password, hashed_password)


def needs_rehash(hashed_password: str) -> bool:
    """
    Check whether the password hash should be upgraded.
    """
    return password_hash.needs_rehash(hashed_password)