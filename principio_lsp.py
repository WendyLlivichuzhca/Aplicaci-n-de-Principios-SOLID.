# Liskov Substitution Principle (LSP) - Ejemplo Real: Cuentas Bancarias

class CuentaBancaria:
    def __init__(self, cliente, saldo_inicial):
        self.cliente = cliente
        self.saldo = saldo_inicial
    def depositar(self, monto):
        self.saldo += monto
        print(f"Depósito de ${monto} realizado. Nuevo saldo: ${self.saldo}")

class CuentaConRetiro(CuentaBancaria):
    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            print(f"Retiro de ${monto} realizado. Saldo restante: ${self.saldo}")
        else:
            print("Saldo insuficiente.")

class CuentaPlazoFijo(CuentaBancaria):
    def generar_intereses(self):
        interes = self.saldo * 0.05
        self.saldo += interes
        print(f"Intereses generados: ${interes}. Nuevo saldo: ${self.saldo}")

def procesar_deposito(cuenta: CuentaBancaria, monto: int):
    cuenta.depositar(monto)

if __name__ == "__main__":
    c1 = CuentaConRetiro("Wendy", 1000)
    c2 = CuentaPlazoFijo("Wendy", 5000)
    procesar_deposito(c1, 200)
    procesar_deposito(c2, 500)
