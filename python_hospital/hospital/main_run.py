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
