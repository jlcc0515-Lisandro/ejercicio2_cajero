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
        saldo += dinero
        historial = historial + [f"deposito: +${dinero}"]
    elif opcion == 3:
        dinero = float(input("dinero a retirar: "))
        saldo -= dinero
        historial = historial + [f"retiro: -${dinero}"]

print("\n--- Resumen de movimientos ---")
for movimiento in historial:
    print(movimiento)