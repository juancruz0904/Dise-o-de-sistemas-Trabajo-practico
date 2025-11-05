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
