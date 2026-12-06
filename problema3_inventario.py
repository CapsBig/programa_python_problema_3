# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación 213022 - 1064
# Problema 3: Determinación de reabastecimiento de inventario
# El Problema 3 consiste en desarrollar una herramienta en Python para gestionar un inventario almacenado en una matriz con el formato: código, nombre, stock actual y stock mínimo requerido.
#El objetivo es determinar qué artículos necesitan reabastecimiento y calcular la cantidad exacta a pedir.

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_informe_reabastecimiento(inventario):
    print("." * 55)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("." * 55)
    print(f"{'Artículo':<30} | {'Cantidad a pedir':>18}")
    print("." * 55)

    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<30} | {cantidad_pedir:>18}")

    print("." * 55)


def main():
    matriz_inventario = [
        ["ART001", "Teclado mecánico", 8, 15],
        ["ART002", "Mouse inalámbrico", 2, 20],
        ["ART003", "Monitor 24 pulgadas", 5, 10],
        ["ART004", "Cable HDMI 2m", 3, 30],
        ["ART005", "Disco SSD 1TB", 4, 12],
        ["ART006", "Audífonos USB", 10, 10],
    ]

    mostrar_informe_reabastecimiento(matriz_inventario)


if __name__ == "__main__":
    main()
