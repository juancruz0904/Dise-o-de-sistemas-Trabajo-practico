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
