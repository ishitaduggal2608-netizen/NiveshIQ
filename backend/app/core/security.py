from pwdlib import PasswordHash

# Create the recommended Argon2 password hasher
password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """Convert a plain password into a secure hash."""
    return password_hash.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    """Check whether the password matches its stored hash."""
    return password_hash.verify(
        plain_password,
        hashed_password
    )