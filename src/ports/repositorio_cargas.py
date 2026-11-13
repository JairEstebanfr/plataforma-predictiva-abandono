from abc import ABC, abstractmethod
from typing import List

from src.domain.registro_carga import RegistroCarga


class RepositorioCargasPort(ABC):
    @abstractmethod
    def guardar(self, carga: RegistroCarga) -> None: ...

    @abstractmethod
    def listar(self) -> List[RegistroCarga]: ...