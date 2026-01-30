"""
Módulo: estadisticas.py
Funcionalidad: Funciones para estadísticas y datos constantes.
"""

from datos import CATEGORIAS, catalogo_libros

def mostrar_categorias():
    """
    Muestra las categorías disponibles (usando tupla).
    """
    print("\n📂 CATEGORÍAS DE LIBROS DISPONIBLES:")
    for i, categoria in enumerate(CATEGORIAS, 1):
        print(f"  {i}. {categoria}")

def mostrar_editoriales_unicas():
    """
    Muestra las editoriales únicas en el catálogo (usando conjunto/set).
    """
    editoriales = {libro["editorial"] for libro in catalogo_libros}
    
    print(f"\n🏢 EDITORIALES ÚNICAS EN CATÁLOGO ({len(editoriales)}):")
    for editorial in sorted(editoriales):
        print(f"  • {editorial}")

def valor_total_inventario(catalogo, indice=0):
    if indice >= len(catalogo):
        return 0
    libro_actual = catalogo[indice]
    valor_parcial = libro_actual["precio"] * libro_actual["stock"]
    valor_restante = valor_total_inventario(catalogo, indice + 1)
    return valor_parcial + valor_restante

def mostrar_valor_inventario():
    total = valor_total_inventario(catalogo_libros)
    print(f"\n💰 VALOR TOTAL DEL INVENTARIO:")
    print(f"   Libros en catálogo: {len(catalogo_libros)}")
    print(f"   Valor total: ${total:,}".replace(",", "."))