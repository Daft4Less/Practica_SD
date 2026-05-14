import xmlrpc.client

proxy = xmlrpc.client.ServerProxy("http://localhost:8080/")

while True:

    print("\n--- MENÚ RPC IMC ---")
    print("1. Calcular IMC")
    print("2. Ver historial")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        peso = float(input("Ingrese peso en kg: "))
        altura = float(input("Ingrese altura en metros: "))

        resultado = proxy.calcular_imc(peso, altura)

        print("\nResultado:")
        print(resultado)

    elif opcion == "2":

        print("\nHistorial de cálculos:")
        print(proxy.historial())

    elif opcion == "3":

        print("Saliendo del cliente...")
        break

    else:
        print("Opción inválida.")