import sys
import os
from pathlib import Path
import shutil

NOMBRE_APP = "TiendaVideojuegos"

def _esEjecutable() -> bool:
    return getattr(sys, "frozen", False)

def _ruta_Recurso(fileRelativa: str) -> Path:
    if _esEjecutable():
        base = Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent))
    else:
        base = Path(__file__).resolve().parent.parent

    return base / fileRelativa

def _rutaFile(file: str) -> Path:
    if not _esEjecutable():
        return Path(__file__).resolve().parent.parent / file

    carpeta = Path(os.getenv("LOCALAPPDATA", Path.home())) / NOMBRE_APP
    carpeta.mkdir(parents=True, exist_ok=True)

    destino = carpeta / file

    if not destino.exists():
        empaquetada = _ruta_Recurso(file)

        if empaquetada.exists():
            shutil.copy2(empaquetada, destino)
    return destino