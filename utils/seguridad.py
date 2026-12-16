import hashlib
import hmac
import secrets

ITERACIONES = 600000


def generar_hash(contrasena, sal=None):
    if sal is None:
        sal = secrets.token_hex(16)

    hash_contrasena = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        bytes.fromhex(sal),
        ITERACIONES
    ).hex()

    return hash_contrasena, sal


def verificar_contrasena(contrasena, hash_guardado, sal):
    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        bytes.fromhex(sal),
        ITERACIONES
    ).hex()

    if hmac.compare_digest(hash_calculado, hash_guardado):
        return True

    # Compatibilidad con contraseñas creadas anteriormente con SHA512
    hash_anterior = hashlib.pbkdf2_hmac(
        "sha512",
        contrasena.encode("utf-8"),
        bytes.fromhex(sal),
        ITERACIONES
    ).hex()

    return hmac.compare_digest(hash_anterior, hash_guardado)