def buscar_libro(catalogo):
    termino = input("Ingrese título o autor a buscar: ").strip().lower()
    
    resultados = []
    for libro in catalogo:
        if (termino in libro["titulo"].lower()) or (termino in libro["autor"].lower()):
            resultados.append(libro)
    
    if resultados:
        print(f"\nSe encontraron {len(resultados)} libro(s):")
        for libro in resultados:
            print(f"- {libro['titulo']} | Autor: {libro['autor']} | Stock: {libro['stock']}")
    else:
        print(f"\nNo se encontraron libros con '{termino}' en título o autor.")
    
    return resultados