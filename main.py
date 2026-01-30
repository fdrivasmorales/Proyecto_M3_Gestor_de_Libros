from datos import catalogo_libros
from modulos.mostrar import mostrar_catalogo
from modulos.buscar import buscar_libro
from modulos.agregar import agregar_libro
from modulos.eliminar import eliminar_libro
from modulos.modificar import modificar_stock
from modulos.estadisticas import mostrar_categorias, mostrar_editoriales_unicas, mostrar_valor_inventario

def menu_principal():
    while True:
        print("\n--- SISTEMA DE GESTIÓN DE LIBROS ---")
        print("1. Ver catálogo completo")
        print("2. Buscar libro (título o autor)")
        print("3. Agregar nuevo libro")
        print("4. Eliminar libro")
        print("5. Modificar stock") 
        print("6. Géneros disponibles")
        print("7. Editoriales disponibles")
        print("8. Valor inventario")
        print("9. Salir")

        
        
        while True:
            opcion = input("Seleccione una opción (1-9): ")
            if opcion in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                break
            else:
                print("❌ Error: Debe ingresar 1, 2, 3, 4, 5, 6, 7 ,8 o 9. Intente nuevamente.")
        
        if opcion == "1":
            mostrar_catalogo(catalogo_libros)
        elif opcion == "2":
            buscar_libro(catalogo_libros)
        elif opcion == "3":
            agregar_libro(catalogo_libros)
        elif opcion == "4":
            eliminar_libro(catalogo_libros)
        elif opcion == "5":
            modificar_stock(catalogo_libros)
        elif opcion == "6":
            mostrar_categorias()
        elif opcion == "7":
            mostrar_editoriales_unicas()     
        elif opcion == "8":
            mostrar_valor_inventario()         
        elif opcion == "9":
            print("¡Hasta pronto!")
            break

if __name__ == "__main__":
    menu_principal()