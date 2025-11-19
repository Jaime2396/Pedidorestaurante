def principal():
    # 2. Los pedidos activos se guardan en una lista.
    pedidos_activos = []

    # --- FUNCIONES DEL SISTEMA ---

    def agregar_pedido():
        print("\n--- AGREGAR NUEVO PEDIDO ---")
        try:
            mesa = int(input("Ingrese el número de mesa: "))
            # Solicitamos los platos separados por coma para crear una lista
            entrada_platos = input("Ingrese los platos (separados por coma): ")
            platos = [p.strip() for p in entrada_platos.split(',')] 
            total = float(input("Ingrese el valor total del pedido: "))

            # 1. Cada pedido se guarda como un diccionario con claves: "mesa", "platos", "total".
            pedido = {
                "mesa": mesa,
                "platos": platos,
                "total": total
            }

            pedidos_activos.append(pedido)
            print(f"✅ Pedido para la mesa {mesa} registrado exitosamente.")
        except ValueError:
            print("❌ Error: Por favor ingrese datos numéricos válidos para mesa y total.")

    def mostrar_pedidos():
        print("\n--- PEDIDOS PENDIENTES ---")
        # 3c. Mostrar todos los pedidos pendientes.
        if not pedidos_activos:
            print("No hay pedidos activos en este momento.")
        else:
            for i, pedido in enumerate(pedidos_activos, 1):
                lista_platos = ", ".join(pedido["platos"])
                print(f"{i}. Mesa: {pedido['mesa']} | Total: ${pedido['total']:.2f} | Platos: {lista_platos}")

    def entregar_pedido():
        print("\n--- ENTREGAR PEDIDO ---")
        mostrar_pedidos() # Mostramos la lista para saber qué borrar
        if not pedidos_activos:
            return

        try:
            mesa_a_borrar = int(input("\nIngrese el número de mesa a marcar como entregado: "))
            encontrado = False
            
            # 3b. Marcar un pedido como entregado (eliminarlo de la lista).
            for pedido in pedidos_activos:
                if pedido["mesa"] == mesa_a_borrar:
                    pedidos_activos.remove(pedido)
                    print(f"✅ Pedido de la mesa {mesa_a_borrar} entregado y eliminado de la lista.")
                    encontrado = True
                    break # Salimos del bucle al encontrar y borrar
            
            if not encontrado:
                print(f"❌ No se encontró un pedido activo para la mesa {mesa_a_borrar}.")
                
        except ValueError:
            print("❌ Error: Ingrese un número de mesa válido.")

    # --- MENÚ PRINCIPAL ---
    while True:
        print("\n" + "="*30)
        print(" CONTROL DE PEDIDOS RESTAURANTE")
        print("="*30)
        print("1. Agregar nuevo pedido")
        print("2. Mostrar pedidos pendientes")
        print("3. Marcar pedido como entregado")
        print("4. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_pedido()
        elif opcion == "2":
            mostrar_pedidos()
        elif opcion == "3":
            entregar_pedido()
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida, intente de nuevo.")

# Ejecutar el programa
if __name__ == "__main__":
    principal()