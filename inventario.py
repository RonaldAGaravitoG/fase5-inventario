"""
Fase 5 - Evaluación Final POA
Problema 3: Reabastecimiento de inventario
Autor: Ronald Alexander Garavito Gómez
"""


def calcular_pedido(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


# Matriz: [Código, Nombre, Stock actual, Stock mínimo requerido]
inventario = [
    ["A001", "Teclado", 12, 20],
    ["A002", "Mouse", 30, 25],
    ["A003", "Monitor", 5, 10],
    ["A004", "Cable HDMI", 8, 8],
    ["A005", "Memoria USB", 3, 15],
    ["A006", "Impresora", 2, 4],
]

print("=== INFORME DE REABASTECIMIENTO ===")
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)
    print(f"{nombre}: pedir {cantidad} unidades")
    
