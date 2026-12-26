import hashlib
import hmac
import os


_PASSWORD_ITERATIONS = 260_000
_PASSWORD_ALGORITHM = "pbkdf2_sha256"


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, _PASSWORD_ITERATIONS
    )
    return (
        f"{_PASSWORD_ALGORITHM}${_PASSWORD_ITERATIONS}"
        f"${salt.hex()}${digest.hex()}"
    )


def verify_password(password: str, stored_hash: str) -> bool:
    parts = stored_hash.split("$")
    if len(parts) == 3 and parts[0] == _PASSWORD_ALGORITHM:
        # Keep existing seeded account hashes working.
        iterations = _PASSWORD_ITERATIONS
        salt_hex, digest_hex = parts[1:]
    elif len(parts) == 4 and parts[0] == _PASSWORD_ALGORITHM:
        try:
            iterations = int(parts[1])
        except ValueError:
            return False
        salt_hex, digest_hex = parts[2:]
    else:
        return False

    try:
        salt = bytes.fromhex(salt_hex)
        expected_digest = bytes.fromhex(digest_hex)
    except ValueError:
        return False

    actual_digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, iterations
    )
    return hmac.compare_digest(actual_digest, expected_digest)
