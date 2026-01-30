
def mostrar_catalogo(catalogo):
    for libro in catalogo:
        print(f"Título: {libro['titulo']}")
        print(f"Autor: {libro['autor']}")
        print(f"Precio: ${libro['precio']}")
        print(f"Editorial: {libro['editorial']}")
        print(f"Stock: {libro['stock']}")
        print("-" * 40)  
        
