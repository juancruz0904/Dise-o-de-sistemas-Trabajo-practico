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
