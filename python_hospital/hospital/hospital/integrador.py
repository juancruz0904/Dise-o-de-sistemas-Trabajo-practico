"""
Archivo integrador generado automaticamente
Directorio: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital
Fecha: 2025-11-05 09:47:16
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: paciente.py
# Ruta: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\paciente.py
# ================================================================================

# hospital/paciente.py (Similar a cultivo.py)
from datetime import date
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from patrones.strategy.estrategias_tratamiento import EstrategiaTratamiento


class Paciente:
    """Contexto que mantiene una referencia a la Estrategia de Tratamiento."""

    def __init__(self, nombre: str, estrategia: 'EstrategiaTratamiento', edad: int):
        self._nombre = nombre
        self._edad = edad
        self._signos = {"presion_sistolica": 120}
        self._estrategia_tratamiento = estrategia

    def set_estrategia(self, nueva_estrategia: 'EstrategiaTratamiento') -> None:
        """Permite cambiar la estrategia de tratamiento en tiempo de ejecución."""
        self._estrategia_tratamiento = nueva_estrategia
        print(f"[{self._nombre}]: Estrategia cambiada a {type(nueva_estrategia).__name__}.")

    def requerimiento_tratamiento(self, signos_vitales: dict) -> str:
        """Delega el cálculo del tratamiento a la estrategia inyectada."""
        print(f"[{self._nombre}]: Calculando tratamiento con {type(self._estrategia_tratamiento).__name__}...")
        self._signos.update(signos_vitales)

        tratamiento = self._estrategia_tratamiento.calcular_tratamiento(
            self._edad, self._signos, self
        )
        print(f"[{self._nombre}]: Tratamiento Requerido: {tratamiento}.")
        return tratamiento

