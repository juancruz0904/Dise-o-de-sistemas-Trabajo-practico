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