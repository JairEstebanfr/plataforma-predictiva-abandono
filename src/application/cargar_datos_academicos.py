from datetime import datetime

from src.domain.registro_carga import RegistroCarga
from src.domain.reglas_calidad import validar_registros
from src.ports.fuente_academica import FuenteAcademicaPort
from src.ports.repositorio_cargas import RepositorioCargasPort


class CargarDatosAcademicos:
    def __init__(self, fuente: FuenteAcademicaPort, repositorio: RepositorioCargasPort,
                 nombre_fuente: str = "academico"):
        self.fuente = fuente
        self.repositorio = repositorio
        self.nombre_fuente = nombre_fuente

    def ejecutar(self) -> RegistroCarga:
        resultado = validar_registros(self.fuente.leer())
        carga = RegistroCarga(
            fecha=datetime.now(),
            fuente=self.nombre_fuente,
            estado="CON_ERRORES" if resultado.errores else "EXITOSA",
            procesados=resultado.procesados,
            validos=len(resultado.validos),
            errores=len(resultado.errores),
            indice_calidad=round(resultado.indice_calidad, 2),
        )
        self.repositorio.guardar(carga)
        return carga