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

