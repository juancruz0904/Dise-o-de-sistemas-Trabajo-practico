# hospital/fabricas/paciente_factory.py

# Importación de la clase Paciente:
# Usamos '..' para ir un nivel hacia arriba (de 'fabricas' a 'hospital').
from ..paciente import Paciente

# Importación de las estrategias:
# Usamos '..' para ir un nivel hacia arriba, y luego apuntamos a 'patrones'.
from ..patrones.strategy.estrategias_tratamiento import (
    TratamientoPediatricoStrategy,
    TratamientoIntensivoStrategy
)

class PacienteFactory:
    """Factoría estática para crear instancias de Paciente."""
    @staticmethod
    def crear_paciente(tipo: str, nombre: str, edad: int) -> Paciente:
        if tipo == "Pediatrico":
            estrategia = TratamientoPediatricoStrategy()
            return Paciente(nombre, estrategia, edad)
        elif tipo == "Geriatrico":
            estrategia = TratamientoIntensivoStrategy()
            return Paciente(nombre, estrategia, edad)
        else:
            raise ValueError(f"Tipo de paciente desconocido: {tipo}")