import os
import hmac

from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

from utilidades.empaquetado import _rutaFile

VARIABLE_ENTORNO = "lulujhgt123pr"
NOMBRE_CLAVE = "clave.key"

_fernet: Fernet | None = None

def _obtener_clave() -> bytes:
    clave = os.environ.get(VARIABLE_ENTORNO)

    if clave:
        return clave.encode()

    ruta = _rutaFile(NOMBRE_CLAVE)

    if not ruta.exists():
        ruta.write_bytes(Fernet.generate_key())
        try:
            os.chmod(ruta, 0o600)
        except OSError:
            pass
    return ruta.read_bytes().strip()

def _obtener_Fernet() -> Fernet:
    global _fernet

    if _fernet is None:
        _fernet = Fernet(_obtener_clave())
    return _fernet

def encriptar(texto: str) -> str:
    return _obtener_Fernet().encrypt(texto.encode("utf-8")).decode("ascii")

def desencriptar(token: str) -> str:
    try:
        return _obtener_Fernet().decrypt(token.encode("ascii")).decode("utf-8")
    except (InvalidToken, UnicodeError):
        raise ValueError("No se pudo desencriptar los datos")

def esta_encriptado(valor: str) -> bool:
    try:
        desencriptar(valor)
        return True
    except ValueError:
        return False

def coinciden(password_ingresado: str, password_guardado: str) -> bool:
    return hmac.compare_digest(password_guardado.encode("utf-8"), password_ingresado.encode("utf-8"))