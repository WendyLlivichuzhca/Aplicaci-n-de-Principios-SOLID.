from abc import ABC, abstractmethod

# Interface Segregation Principle (ISP) - Ejemplo Real: Impresoras

class Impresora(ABC):
    @abstractmethod
    def imprimir(self, documento): pass

class Escaner(ABC):
    @abstractmethod
    def escanear(self, documento): pass

class ImpresoraOficina(Impresora, Escaner):
    def imprimir(self, documento): print(f"Imprimiendo: {documento}")
    def escanear(self, documento): print(f"Escaneando: {documento}")

class ImpresoraBasica(Impresora):
    def imprimir(self, documento): print(f"Imprimiendo básico: {documento}")

if __name__ == "__main__":
    ofi = ImpresoraOficina()
    ofi.imprimir("Contrato")
    ofi.escanear("DNI")
    basica = ImpresoraBasica()
    basica.imprimir("Tarea")
