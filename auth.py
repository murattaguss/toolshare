# Şifre hashleme ve doğrulama (PBKDF2-SHA256, sadece standart kütüphane)

import hashlib
import hmac
import secrets

ITERATIONS = 260000


def hash_password(password: str) -> str:
    """Şifreyi rastgele salt ile hashler. Sonuç: pbkdf2_sha256$iterasyon$salt$hash"""
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), ITERATIONS)
    return f"pbkdf2_sha256${ITERATIONS}${salt}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    """Girilen şifreyi veritabanındaki hash ile karşılaştırır."""
    try:
        algorithm, iterations, salt, expected = stored.split("$")
    except (ValueError, AttributeError):
        return False
    if algorithm != "pbkdf2_sha256":
        return False
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), int(iterations))
    return hmac.compare_digest(digest.hex(), expected)
