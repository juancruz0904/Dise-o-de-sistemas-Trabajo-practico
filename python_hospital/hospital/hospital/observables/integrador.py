"""
Archivo integrador generado automaticamente
Directorio: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\observables
Fecha: 2025-11-05 09:47:16
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\observables\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: monitor.py
# Ruta: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\observables\monitor.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/3: monitor_signos.py
# Ruta: C:\Users\JUAN CRUZ\OneDrive\Diseño de sistemas\Parciales\python_hospital\hospital\hospital\observables\monitor_signos.py
# ================================================================================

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


