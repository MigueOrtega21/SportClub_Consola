
import hashlib
import hmac
import secrets


ITERACIONES = 600000


def generar_hash(contrasena, sal=None):
    if sal is None:
        sal = secrets.token_hex(16)

    hash_contrasena = hashlib.pbkdf2_hmac(
        "sha512",
        contrasena.encode("utf-8"),
        bytes.fromhex(sal),
        ITERACIONES
    ).hex()

    return hash_contrasena, sal


def verificar_contrasena(contrasena, hash_guardado, sal):
    hash_calculado, _ = generar_hash(contrasena, sal)

    return hmac.compare_digest(
        hash_calculado,
        hash_guardado
    )
