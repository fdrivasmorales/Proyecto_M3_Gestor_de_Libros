def eliminar_libro(catalogo):
    if not catalogo:
        print("❌ El catálogo está vacío. No hay libros para eliminar.")
        return catalogo
    
    print("\n--- ELIMINAR LIBRO ---")
    titulo_a_eliminar = input("Ingrese el título EXACTO del libro a eliminar: ").strip()
    
    libro_encontrado = None
    for libro in catalogo:
        if libro["titulo"].lower() == titulo_a_eliminar.lower():
            libro_encontrado = libro
            break
    
    if libro_encontrado:
        print(f"\nLibro encontrado:")
        print(f"Título: {libro_encontrado['titulo']}")
        print(f"Autor: {libro_encontrado['autor']}")
        print(f"Precio: ${libro_encontrado['precio']}")
        print(f"Stock: {libro_encontrado['stock']}")
        
        confirmacion = input("\n¿Está seguro de eliminar este libro? (s/n): ").strip().lower()
        
        if confirmacion == "s":
            catalogo.remove(libro_encontrado)
            print(f"✅ Libro '{libro_encontrado['titulo']}' eliminado exitosamente.")
        else:
            print("❌ Eliminación cancelada.")
    else:
        print(f"❌ No se encontró ningún libro con título '{titulo_a_eliminar}'.")
    
    return catalogo