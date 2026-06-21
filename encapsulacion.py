class CuentaBancaria:
    def __init__(self, saldo=0):
        self.__saldo = saldo
    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"Depósito exitoso. Nuevo saldo: {self.__saldo}")
        else:
            print("Cantidad a depositar debe ser mayor que cero.")

    def retirar(self, cantidad):
        if cantidad > 0 and cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"Retiro exitoso. Nuevo saldo: {self.__saldo}")
        else:
            print("Cantidad a retirar debe ser mayor que cero y menor o igual al saldo disponible.")

    def mostrar_saldo(self):
        print(f"El saldo de la cuenta es: {self.__saldo}")
cuenta = CuentaBancaria(100)
cuenta.depositar(50)
cuenta.retirar(30)
print(f"Saldo actual: {cuenta.mostrar_saldo()}")
