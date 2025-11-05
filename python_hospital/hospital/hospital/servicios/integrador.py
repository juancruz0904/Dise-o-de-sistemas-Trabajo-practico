"""
Archivo integrador generado automaticamente
Directorio: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\servicios
Fecha: 2025-11-05 09:47:16
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\servicios\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: servicio_paciente_registry.py
# Ruta: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\servicios\servicio_paciente_registry.py
# ================================================================================

# hospital/servicios/servicio_paciente_registry.py

from typing import Callable, Dict, Type
# Asume que existen clases PacientePediatrico, PacienteGeriatrico, etc.
from paciente import Paciente

# Definición del tipo para las funciones handler
ManejarTratamientoHandler = Callable[[Paciente], str]

class PacienteServiceRegistry:
    """
    Centraliza el despacho de operaciones (Ej: manejar tratamiento, asignar cama)
    basado en el TIPO de Paciente (similar a Pino, Olivo, etc.).
    """
    def __init__(self):
        # Mapea la clase de Paciente a su función de manejo específica
        self._handlers: Dict[Type[Paciente], ManejarTratamientoHandler] = {
            # PacientePediatrico: self._manejar_pediatrico, # Ejemplo
            # PacienteGeriatrico: self._manejar_geriatrico, # Ejemplo
        }

    def _manejar_pediatrico(self, paciente: Paciente) -> str:
        """Lógica de manejo específica para pacientes pediátricos."""
        # Delega al método del paciente, que a su vez usa su Strategy inyectada
        return paciente.requerimiento_tratamiento({})

    def asignar_cama(self, paciente: Paciente) -> str:
        """Método de Dispatch (Despacho): Selecciona y ejecuta el handler correcto."""
        tipo_paciente = type(paciente)

        if tipo_paciente not in self._handlers:
            raise ValueError(f"Tipo de paciente desconocido en el Registry: {tipo_paciente.__name__}.")

        handler = self._handlers[tipo_paciente]
        return handler(paciente)


