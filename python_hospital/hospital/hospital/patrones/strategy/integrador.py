"""
Archivo integrador generado automaticamente
Directorio: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\patrones\strategy
Fecha: 2025-11-05 09:47:16
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\patrones\strategy\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: estrategias_tratamiento.py
# Ruta: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\patrones\strategy\estrategias_tratamiento.py
# ================================================================================

# hospital/patrones/strategy/estrategias_tratamiento.py
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

# Evita dependencia circular
if TYPE_CHECKING:
    from paciente import Paciente


class EstrategiaTratamiento(ABC):
    """Interfaz para calcular el tratamiento requerido (Ej: dosis, tipo de terapia)."""

    @abstractmethod
    def calcular_tratamiento(
            self,
            edad: int,
            signos_vitales: dict,
            paciente: 'Paciente'
    ) -> str:
        """Retorna la descripción del tratamiento o dosis necesaria."""
        pass

# 1. Tratamiento Pediátrico (por edad)
class TratamientoPediatricoStrategy(EstrategiaTratamiento):
    def calcular_tratamiento(self, edad: int, signos_vitales: dict, paciente: 'Paciente') -> str:
        if edad < 2:
            return "Dosis Pediátrica Baja (Observación 24h)"
        elif edad < 12:
            return "Dosis Pediátrica Estándar (Revisión diaria)"
        else:
            return "Tratamiento de Adolescente"

# 2. Tratamiento Intensivo (por condición crítica)
class TratamientoIntensivoStrategy(EstrategiaTratamiento):
    def calcular_tratamiento(self, edad: int, signos_vitales: dict, paciente: 'Paciente') -> str:
        presion = signos_vitales.get('presion_sistolica', 120)
        if presion < 90:
            return "Urgencia: Vasoactivos y UCI (Presión Baja)"
        return "Tratamiento Estándar (Control de signos)"

# ================================================================================
# ARCHIVO 3/3: inyeccion_inicial.py
# Ruta: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\patrones\strategy\inyeccion_inicial.py
# ================================================================================

from paciente import Paciente
from patrones.strategy.estrategias_tratamiento import (
    TratamientoPediatricoStrategy,
    TratamientoIntensivoStrategy
)

# --- A. Inyección Inicial (Estrategia por defecto) ---
print("--- A. Asignación Inicial de Estrategia ---")

# Un paciente de 5 años con una estrategia pediátrica por defecto
paciente_a = Paciente(
    nombre="Lucas",
    estrategia=TratamientoPediatricoStrategy(),
    edad=5
)

# Tratamiento inicial: usa la lógica Pediátrica (Edad < 12)
signos_normales = {"presion_sistolica": 105, "temperatura": 37.0}
paciente_a.requerimiento_tratamiento(signos_normales)
# Salida esperada: Tratamiento Pediátrico Estándar

print("-" * 30)

# --- B. Cambio de Estrategia en Tiempo de Ejecución ---
print("--- B. El médico cambia a Tratamiento Intensivo por sospecha ---")

# El médico decide cambiar dinámicamente la estrategia del paciente
nueva_estrategia = TratamientoIntensivoStrategy()
paciente_a.set_estrategia(nueva_estrategia)
# Salida esperada: Estrategia de absorción cambiada a TratamientoIntensivoStrategy.

# Ahora, el mismo paciente es evaluado con la nueva estrategia
signos_criticos = {"presion_sistolica": 85, "temperatura": 39.5}
paciente_a.requerimiento_tratamiento(signos_criticos)
# Salida esperada: Urgencia: Vasoactivos y UCI (Presión Baja) (por presión < 90)


