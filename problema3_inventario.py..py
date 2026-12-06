# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA | Problema 3: Control de Inventario
# ==============================================================================

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo según su stock.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def mostrar_reporte_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo
    junto con la cantidad exacta que debe ser solicitada.
    """
    print("=" * 55)
    print("       REPORTE DE REABASTECIMIENTO DE INVENTARIO       ")
    print("=" * 55)
    print(f"{'ARTÍCULO':<30} | {'CANTIDAD A PEDIR':>20}")
    print("-" * 55)

    for articulo in matriz_inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<30} | {cantidad_pedir:>20}")

    print("=" * 55)

# Programa principal
if __name__ == "__main__":
    # Matriz con formato: [Código, Nombre del artículo, Stock actual, Stock mínimo]
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 8, 15],
        ["ART-002", "Mouse Inalámbrico", 25, 20],
        ["ART-003", "Monitor LED 24 pulgadas", 4, 10],
        ["ART-004", "Cable HDMI 2 metros", 30, 30],
        ["ART-005", "Memoria USB 64GB", 12, 25],
        ["ART-006", "Diadema con Micrófono", 3, 8]
    ]

    mostrar_reporte_reabastecimiento(inventario)

