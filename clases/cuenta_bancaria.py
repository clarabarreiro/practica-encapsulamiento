class CuentaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.__titular = titular #Usando 2 guiones bajos hacemos privado el atributo. No se puede acceder desde afuera
        self.__saldo = saldo_inicial

#Setter (editor, configurador)
    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"¡Deposito de ${cantidad} fue exitosos!")
        else:
            print("Error: la cantidad a depositar debe ser mayor a 0")


    def retirar(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"Se han retirado {cantidad} exitosamente")
        else:
            print("Fondos insuficientes o cantidad inválida")

#Getter (Obtener información privada a través de un método público)

    def obtener_saldo(self):
        return f"El saldo actual es de ${self.__saldo}"