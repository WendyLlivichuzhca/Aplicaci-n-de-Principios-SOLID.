from abc import ABC, abstractmethod

# Dependency Inversion Principle (DIP) - Ejemplo Real: Notificaciones

class ServicioNotificacion(ABC):
    @abstractmethod
    def enviar(self, mensaje): pass

class EmailService(ServicioNotificacion):
    def enviar(self, mensaje): print(f"Email: {mensaje}")

class SMSService(ServicioNotificacion):
    def enviar(self, mensaje): print(f"SMS: {mensaje}")

class SistemaAlerta:
    def __init__(self, canal: ServicioNotificacion):
        self.canal = canal
    def avisar(self, alerta):
        self.canal.enviar(alerta)

if __name__ == "__main__":
    notifier = EmailService()
    alerta = SistemaAlerta(notifier)
    alerta.avisar("¡Alerta de seguridad!")
