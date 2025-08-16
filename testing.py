saldo = 900000  

print("\n--- ✮⋆˙ CAJERO AUTOMÁTICO ✮⋆˙ ---")


#   PARTE IMPERATIVA

while True:  # Un solo ciclo
    opcion = input("\n1. Consultar saldo\n2. Depositar\n3. Retirar\n4. Salir\nElige: ")

    # Un condicional que maneja todo
    if opcion == "1":
        print(f"💰 Saldo actual: ${saldo}")
    elif opcion == "2":
        monto = float(input("Monto a depositar: "))
        if monto > 0:
            saldo += monto
            print(f"✅ Depósito exitoso. Nuevo saldo: ${saldo}")
        else:
            print("❌ Monto inválido.")
    elif opcion == "3":
        monto = float(input("Monto a retirar: "))
        if 0 < monto <= saldo:
            saldo -= monto
            print(f"✅ Retiro exitoso. Nuevo saldo: ${saldo}")
        else:
            print("❌ Fondos insuficientes o monto inválido.")
    elif opcion == "4":
        print("Gracias por usar el cajero (modo imperativo) 👋")
        break
    else:
        print("Opción inválida.")


#   PARTE DECLARATIVA

operaciones = {
    "1": lambda s: (print(f"💰 Saldo actual: ${s}"), s)[1],
    "2": lambda s: s + (m := float(input("Monto a depositar: "))) if m > 0 else s,
    "3": lambda s: s - (m := float(input("Monto a retirar: "))) if 0 < m <= s else s
}

while True:
    opcion = input("\n1. Consultar saldo\n2. Depositar\n3. Retirar\n4. Salir\nElige: ")
    saldo = operaciones.get(opcion, lambda s: s)(saldo) if opcion in operaciones else saldo
    if opcion == "4":
        print("Gracias por usar el cajero 🤗")
        break
