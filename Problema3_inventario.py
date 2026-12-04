# Curso: Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
# Problema 3: Inventario y reabastecimiento

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir de un artículo.
    Si el stock actual es menor al mínimo requerido, retorna la diferencia.
    Si el stock actual es mayor o igual al mínimo, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reporte_reabastecimiento(inventario):
    """
    Recorre la matriz de inventario e imprime el nombre de cada artículo junto con la cantidad exacta que debe ser solicitada.
    """
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    print(f"{'Artículo':<25} | {'Cantidad a pedir':>16}")
    print("-" * 44)

    for articulo in inventario:
        # Formato de cada fila: [Código, Nombre, Stock actual, Stock mínimo]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"{nombre:<25} | {cantidad_pedir:>16}")


def main():
    # Matriz con al menos 5 artículos:
    # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["A001", "Teclado USB", 8, 15],
        ["A002", "Mouse inalámbrico", 20, 10],
        ["A003", "Monitor 24 pulgadas", 3, 6],
        ["A004", "Cable HDMI", 12, 12],
        ["A005", "Diadema con micrófono", 4, 10],
    ]

    mostrar_reporte_reabastecimiento(inventario)


if __name__ == "__main__":
    main()
    