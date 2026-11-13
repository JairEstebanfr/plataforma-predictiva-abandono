import sqlite3
from contextlib import closing
from datetime import datetime
from typing import List

from src.domain.registro_carga import RegistroCarga
from src.ports.repositorio_cargas import RepositorioCargasPort


class SqliteCargasAdapter(RepositorioCargasPort):
    def __init__(self, ruta: str = "plataforma.db"):
        self.ruta = ruta
        with closing(sqlite3.connect(self.ruta)) as con, con:
            con.execute(
                """CREATE TABLE IF NOT EXISTS cargas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    fecha TEXT, fuente TEXT, estado TEXT,
                    procesados INTEGER, validos INTEGER,
                    errores INTEGER, indice_calidad REAL)"""
            )

    def guardar(self, carga: RegistroCarga) -> None:
        with closing(sqlite3.connect(self.ruta)) as con, con:
            con.execute(
                "INSERT INTO cargas (fecha, fuente, estado, procesados, validos, errores, indice_calidad) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (carga.fecha.isoformat(), carga.fuente, carga.estado, carga.procesados,
                 carga.validos, carga.errores, carga.indice_calidad),
            )

    def listar(self) -> List[RegistroCarga]:
        with closing(sqlite3.connect(self.ruta)) as con:
            filas = con.execute(
                "SELECT fecha, fuente, estado, procesados, validos, errores, indice_calidad "
                "FROM cargas ORDER BY id"
            ).fetchall()
        return [RegistroCarga(datetime.fromisoformat(f[0]), *f[1:]) for f in filas]