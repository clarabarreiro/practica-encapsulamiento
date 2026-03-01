from clases.cuenta_bancaria import CuentaBancaria

# Creamos instancia
cuenta = CuentaBancaria("Clara", 1000)

# -----------------------------------------

# Intentar acceder a datos privados
#print(cuenta.__saldo)

# -----------------------------------------

#Intentar modificar el salod y titular de forma directa
#cuenta.__titular = "Clara Lucia"
#cuenta.__saldo = 10000

#print(cuenta.obtener_saldo())

# -------------------------------------------

#obtener saldo inicial
print(cuenta.obtener_saldo())

#Agregar $500 y volver a obtener saldo
cuenta.depositar(500)
print(cuenta.obtener_saldo())

#Retirar $1000 y volver a obtener saldo
cuenta.retirar(1000)
print(cuenta.obtener_saldo())