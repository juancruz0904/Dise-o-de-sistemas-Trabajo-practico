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
