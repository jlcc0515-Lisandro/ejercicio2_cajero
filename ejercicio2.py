saldo = 1000
print("bienvenido al Cajero automatico")
opcion = 0

while opcion != 4:
    print("--- Menu ---")
    print("1. saldo / 2. depositar / 3. retirar / 4. salir")
    opcion = int(input("selecciona una opcion: "))
    
    if opcion == 1:
        print(f"saldo: ${saldo}")
    elif opcion == 2:
        dinero = float(input("dinero a depositar: "))
        saldo += dinero
    elif opcion == 3:
        dinero = float(input("dinero a retirar: "))
        saldo -= dinero