from src.adapters.csv_academico import CsvAcademicoAdapter
from src.adapters.sqlite_cargas import SqliteCargasAdapter
from src.application.cargar_datos_academicos import CargarDatosAcademicos


def test_ti01_registra_la_carga(tmp_path):
    repo = SqliteCargasAdapter(str(tmp_path / "prueba.db"))
    caso = CargarDatosAcademicos(CsvAcademicoAdapter("data/academico.csv"), repo)

    carga = caso.ejecutar()
    guardadas = repo.listar()

    assert len(guardadas) == 1
    assert guardadas[0].fuente == "academico"
    assert guardadas[0].estado == "CON_ERRORES"
    assert guardadas[0].procesados == 910
    assert guardadas[0].indice_calidad == carga.indice_calidad