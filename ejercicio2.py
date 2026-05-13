saldo = 1000
historial = [] 

print("bienvenido al Cajero automatico")

opcion = 0

while opcion != 4:
    print("--- Menu ---")
    print("1. saldo / 2. depositar / 3. retirar / 4. salir")
    
    opcion = int(input("selecciona una opcion: "))

    if opcion == 1:
        print(f"saldo: ${saldo}")
        historial = historial + [f"consulta de saldo: ${saldo}"]

    elif opcion == 2:
        dinero = float(input("dinero a depositar: "))
        if dinero > 0:
            saldo += dinero
            historial = historial + [f"deposito: +${dinero}"]
            print("deposito exitoso.")
        else:
            print("monto invalido.")

    elif opcion == 3:
        dinero = float(input("dinero a retirar: "))
        if dinero <= saldo and dinero > 0:
            saldo -= dinero
            historial = historial + [f"retiro: -${dinero}"]
            print("retiro exitoso.")
        else:
            print("saldo insuficiente o monto invalido.")

    elif opcion == 4:
        print("\n--- resumen de movimientos ---")
        for item in historial:
            print(item)
        print("gracias por usar nuestro banco.")