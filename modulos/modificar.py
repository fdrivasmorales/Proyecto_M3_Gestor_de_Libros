def modificar_stock(catalogo):
    if not catalogo:
        print("❌ El catálogo está vacío. No hay libros para modificar.")
        return catalogo
    
    print("\n--- MODIFICAR STOCK DE LIBRO ---")
    titulo_a_modificar = input("Ingrese el título EXACTO del libro a modificar: ").strip()
    
    libro_encontrado = None
    for libro in catalogo:
        if libro["titulo"].lower() == titulo_a_modificar.lower():
            libro_encontrado = libro
            break
    
    if libro_encontrado:
        print(f"\nLibro encontrado:")
        print(f"Título: {libro_encontrado['titulo']}")
        print(f"Autor: {libro_encontrado['autor']}")
        print(f"Stock actual: {libro_encontrado['stock']}")
        
        
        while True:
            try:
                nuevo_stock = int(input("\nIngrese el nuevo stock (cantidad disponible): "))
                if nuevo_stock < 0:
                    print("❌ El stock no puede ser negativo.")
                    continue
                break
            except ValueError:
                print("❌ Debe ingresar un número entero válido.")
        
        
        confirmacion = input(f"¿Cambiar stock de {libro_encontrado['stock']} a {nuevo_stock}? (s/n): ").strip().lower()
        
        if confirmacion == "s":
            libro_encontrado["stock"] = nuevo_stock
            print(f"✅ Stock de '{libro_encontrado['titulo']}' actualizado a {nuevo_stock}.")
        else:
            print("❌ Modificación cancelada.")
    else:
        print(f"❌ No se encontró ningún libro con título '{titulo_a_modificar}'.")
    
    return catalogo