# ============================================================
# Nombre del estudiante: Hayder Johan Peñarete
# Grupo: 213022_1012
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# ============================================================

# Problema 3: Gestión de inventario y reabastecimiento

# Matriz con los datos de los artículos
# Formato: [Código, Nombre, Stock actual, Stock mínimo]
INVENTARIO = [
    ["A001", "Camisa Casual", 12, 10],
    ["A002", "Pantalón Denim", 4, 8],
    ["A003", "Chaqueta Lona", 8, 10],
    ["A004", "Zapatos Deportivos", 2, 5],
    ["A005", "Gorra", 15, 12]
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta a pedir para un artículo.

    Args:
        stock_actual (int): Cantidad actual en inventario.
        stock_minimo (int): Cantidad mínima requerida.

    Returns:
        int: Cantidad a pedir (0 si no se necesita).
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_informe(lista_inventario):
    """
    Genera un informe con la cantidad a pedir de cada artículo.

    Args:
        lista_inventario (list): Matriz con los datos del inventario.

    Returns:
        None
    """
    print("========== INFORME DE REABASTECIMIENTO ==========")
    print(f"{'Artículo':<25} {'Cantidad a pedir':<15}")
    print("-" * 40)

    for articulo in lista_inventario:
        try:
            codigo = articulo[0]
            nombre = articulo[1]
            stock_actual = articulo[2]
            stock_minimo = articulo[3]

            cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

            print(f"{nombre:<25} {cantidad:<15}")

        except (IndexError, TypeError) as e:
            print(f"Error procesando artículo: {e}")


# Punto de entrada del programa
if __name__ == "__main__":
    generar_informe(INVENTARIO)
