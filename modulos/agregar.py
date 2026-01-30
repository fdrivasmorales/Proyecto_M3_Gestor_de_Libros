def agregar_libro(catalogo):
    print("\n--- AGREGAR NUEVO LIBRO ---")
    
    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()
    
    while True:
        try:
            precio = int(input("Precio (entero, ej: 24500): "))
            if precio <= 0:
                print("❌ El precio debe ser mayor a 0.")
                continue
            break
        except ValueError:
            print("❌ Debe ingresar un número entero válido.")
    
    editorial = input("Editorial: ").strip()
    
    while True:
        try:
            stock = int(input("Stock (cantidad disponible): "))
            if stock < 0:
                print("❌ El stock no puede ser negativo.")
                continue
            break
        except ValueError:
            print("❌ Debe ingresar un número entero válido.")
    
    nuevo_libro = {
        "titulo": titulo,
        "autor": autor,
        "precio": precio,
        "editorial": editorial,
        "stock": stock
    }
    
    catalogo.append(nuevo_libro)
    print(f"✅ Libro '{titulo}' agregado exitosamente al catálogo.")
    
    return catalogo