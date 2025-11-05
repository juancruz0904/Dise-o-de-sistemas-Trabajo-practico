"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital
Fecha de generacion: 2025-11-05 09:47:16
Total de archivos integrados: 16
Total de directorios procesados: 7
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: hospital
#   1. __init__.py
#   2. paciente.py
#
# DIRECTORIO: hospital\fabricas
#   3. __init__.py
#   4. paciente_factory.py
#   5. patrones.py
#
# DIRECTORIO: hospital\observables
#   6. __init__.py
#   7. monitor.py
#   8. monitor_signos.py
#
# DIRECTORIO: hospital\observadores
#   9. __init__.py
#   10. alertas_hospitalarias.py
#
# DIRECTORIO: hospital\patrones
#   11. __init__.py
#
# DIRECTORIO: hospital\patrones\strategy
#   12. __init__.py
#   13. estrategias_tratamiento.py
#   14. inyeccion_inicial.py
#
# DIRECTORIO: hospital\servicios
#   15. __init__.py
#   16. servicio_paciente_registry.py
#



################################################################################
# DIRECTORIO: hospital
################################################################################

# ==============================================================================
# ARCHIVO 1/16: __init__.py
# Directorio: hospital
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 2/16: paciente.py
# Directorio: hospital
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\paciente.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: hospital\fabricas
################################################################################

# ==============================================================================
# ARCHIVO 3/16: __init__.py
# Directorio: hospital\fabricas
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\fabricas\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 4/16: paciente_factory.py
# Directorio: hospital\fabricas
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\fabricas\paciente_factory.py
# ==============================================================================

# hospital/fabricas/paciente_factory.py

# Importación de la clase Paciente:
# Usamos '..' para ir un nivel hacia arriba (de 'fabricas' a 'hospital').
from .paciente import Paciente

# Importación de las estrategias:
# Usamos '..' para ir un nivel hacia arriba, y luego apuntamos a 'patrones'.
from .patrones.strategy.estrategias_tratamiento import (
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

# ==============================================================================
# ARCHIVO 5/16: patrones.py
# Directorio: hospital\fabricas
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\fabricas\patrones.py
# ==============================================================================

from fabricas.paciente_factory import PacienteFactory
from servicios.servicio_paciente_registry import PacienteServiceRegistry
# Asume que PacienteFactory y PacienteServiceRegistry están implementados con tipos.

print("\n--- DEMOSTRACIÓN DE FACTORY Y REGISTRY ---")

# 1. Uso del Factory para crear Pacientes (Inyección estática de estrategia)
print("--- A. Creación con Factory ---")

# La Factory encapsula la lógica de inicialización.
paciente_p = PacienteFactory.crear_paciente("Pediatrico", "Sara", 8)
# paciente_p ahora tiene una TratamientoPediatricoStrategy inyectada.

paciente_g = PacienteFactory.crear_paciente("Geriatrico", "Don Carlos", 75)
# paciente_g ahora tiene una TratamientoIntensivoStrategy inyectada.

print(f"Paciente Creado: {paciente_p.nombre} ({type(paciente_p).__name__}).")

print("-" * 30)

# 2. Uso del Registry para la gestión (Despacho dinámico)
print("--- B. Gestión con Registry ---")

# Simulación: El sistema necesita asignar una cama a un paciente
registry = PacienteServiceRegistry()
registry._handlers = {
    type(paciente_p): registry._manejar_pediatrico, # Agregamos el handler para la demo
    type(paciente_g): registry._manejar_pediatrico  # Usamos el mismo handler para el ejemplo
}

# El Registry decide qué handler ejecutar basado en el tipo de paciente_p
tratamiento_sara = registry.asignar_cama(paciente_p)
print(f"[Registry] - Tratamiento asignado a Sara: {tratamiento_sara}")
# Salida: Se llama al handler _manejar_pediatrico, que usa la estrategia de Sara.

print("-" * 30)

# El Registry decide qué handler ejecutar basado en el tipo de paciente_g
tratamiento_carlos = registry.asignar_cama(paciente_g)
print(f"[Registry] - Tratamiento asignado a Carlos: {tratamiento_carlos}")
# Salida: Se llama al handler _manejar_geriatrico, que usa la estrategia de Carlos.



################################################################################
# DIRECTORIO: hospital\observables
################################################################################

# ==============================================================================
# ARCHIVO 6/16: __init__.py
# Directorio: hospital\observables
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\observables\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 7/16: monitor.py
# Directorio: hospital\observables
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\observables\monitor.py
# ==============================================================================

from observables.monitor_signos import MonitorSignosVitales
from observadores.alertas_hospitalarias import DisplayEnfermeria, AlertaShock

print("\n--- DEMOSTRACIÓN DEL PATRÓN OBSERVER (Monitoreo) ---")

# 1. Crear el Observable (Sujeto)
monitor = MonitorSignosVitales({"presion_sistolica": 120, "temperatura": 37.0})

# 2. Crear los Observadores
panel_cama1 = DisplayEnfermeria()
sistema_alerta = AlertaShock(umbral_presion=90)

# 3. Suscribir los Observadores al Monitor
monitor.agregar_observador(panel_cama1)
monitor.agregar_observador(sistema_alerta)

print("\n--- 1er Evento: Cambio menor ---")
# El monitor actualiza los signos (notifica a todos)
monitor.actualizar_signos({"temperatura": 38.5})
# Salida esperada: DisplayEnfermeria muestra la temperatura. AlertaShock dice "Presión segura."

print("\n--- 2do Evento: Cambio crítico ---")
# El monitor actualiza los signos
monitor.actualizar_signos({"presion_sistolica": 80})
# Salida esperada: DisplayEnfermeria muestra T=38.5. AlertaShock dispara " [ALERTA DE SHOCK]..."


# ==============================================================================
# ARCHIVO 8/16: monitor_signos.py
# Directorio: hospital\observables
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\observables\monitor_signos.py
# ==============================================================================

# hospital/observables/monitor_signos.py
from __future__ import annotations
from typing import List
from abc import ABC, abstractmethod


# Interfaces base (omito el código completo para brevedad, similar a observer.py)
# class Observer[T](ABC): ...
# class Observable[T](ABC): ...

class MonitorSignosVitales(Observable[dict]):
    """El Sujeto Concreto que mantiene el estado (signos vitales) y notifica."""

    def __init__(self, signos_iniciales: dict):
        super().__init__()
        self._signos = signos_iniciales

    def actualizar_signos(self, nuevos_signos: dict):
        print(f"\n🩺 Signos Vitales actualizados: {self._signos} -> {nuevos_signos}")
        self._signos.update(nuevos_signos)
        # Notifica a los observadores con el nuevo estado completo
        self.notificar_observadores(self._signos)



################################################################################
# DIRECTORIO: hospital\observadores
################################################################################

# ==============================================================================
# ARCHIVO 9/16: __init__.py
# Directorio: hospital\observadores
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\observadores\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 10/16: alertas_hospitalarias.py
# Directorio: hospital\observadores
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\observadores\alertas_hospitalarias.py
# ==============================================================================

# hospital/observadores/alertas_hospitalarias.py

class DisplayEnfermeria(Observer[dict]):
    """Muestra la actualización de los signos en el panel de enfermería."""

    def actualizar(self, signos: dict) -> None:
        temp = signos.get('temperatura', 'N/A')
        print(f"[Panel Enfermería]: Temperatura paciente: {temp}°C.")


class AlertaShock(Observer[dict]):
    """Alerta si la presión arterial sistólica cae por debajo de un umbral."""

    def __init__(self, umbral_presion: int = 90):
        self.umbral = umbral_presion

    def actualizar(self, signos: dict) -> None:
        presion_sistolica = signos.get('presion_sistolica', 120)
        if presion_sistolica < self.umbral:
            print(f" [ALERTA DE SHOCK]: Presión crítica ({presion_sistolica} mmHg). ¡Activar protocolo de urgencia!")
        else:
            print(f"[AlertaShock]: Presión segura.")




################################################################################
# DIRECTORIO: hospital\patrones
################################################################################

# ==============================================================================
# ARCHIVO 11/16: __init__.py
# Directorio: hospital\patrones
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\patrones\__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: hospital\patrones\strategy
################################################################################

# ==============================================================================
# ARCHIVO 12/16: __init__.py
# Directorio: hospital\patrones\strategy
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\patrones\strategy\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 13/16: estrategias_tratamiento.py
# Directorio: hospital\patrones\strategy
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\patrones\strategy\estrategias_tratamiento.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 14/16: inyeccion_inicial.py
# Directorio: hospital\patrones\strategy
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\patrones\strategy\inyeccion_inicial.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: hospital\servicios
################################################################################

# ==============================================================================
# ARCHIVO 15/16: __init__.py
# Directorio: hospital\servicios
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\servicios\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 16/16: servicio_paciente_registry.py
# Directorio: hospital\servicios
# Ruta completa: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\servicios\servicio_paciente_registry.py
# ==============================================================================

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



################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 16
# Generado: 2025-11-05 09:47:16
################################################################################

# main_run.py

# Importa el Factory usando la ruta de paquete completa
from hospital.fabricas.paciente_factory import PacienteFactory
# Importa otros módulos que prueban el sistema...
from hospital.paciente import Paciente


def main():
    # --- EJEMPLO DE USO ---
    print("Iniciando Sistema Hospitalario...")

    # 1. Crear pacientes
    paciente_1 = PacienteFactory.crear_paciente("Pediatrico", "Lucas", 8)
    paciente_2 = PacienteFactory.crear_paciente("Geriatrico", "Elena", 72)

    # 2. Probar la estrategia inyectada
    signos_lucas = {"presion_sistolica": 110, "temperatura": 37.5}
    paciente_1.requerimiento_tratamiento(signos_lucas)

    # 3. Probar la otra estrategia inyectada
    signos_elena = {"presion_sistolica": 80, "temperatura": 36.0}
    paciente_2.requerimiento_tratamiento(signos_elena)

if __name__ == "__main__":
    main()