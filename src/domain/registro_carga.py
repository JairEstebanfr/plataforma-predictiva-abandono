from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class RegistroCarga:
    fecha: datetime
    fuente: str
    estado: str  # "EXITOSA" o "CON_ERRORES"
    procesados: int
    validos: int
    errores: int
    indice_calidad: float