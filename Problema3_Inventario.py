 
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion
# Codigo: 213022
# Fase 5 - Evaluacion Final POA
# Grupo: 213022_853
# Problema 3: Control de inventario
# Programa: Ingenieria de Sistemas
# Codigo Fuente: autoria propia

# Funcion para calcular la cantidad de articulos que se deben pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Matriz con la informacion de los articulos
inventario = [
    ["A001", "Mouse", 5, 10],
    ["A002", "Teclado", 15, 10],
    ["A003", "Monitor", 2, 8],
    ["A004", "Audifonos", 4, 12],
    ["A005", "Webcam", 10, 10]
]


# Mostrar el encabezado del programa
print("======================================")
print("       SISTEMA DE CONTROL DE INVENTARIO")
print("======================================")

# Recorrer los articulos de la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Calcular la cantidad que se debe solicitar
    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    # Mostrar los resultados
    print("--------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad_pedir)

print("--------------------------------------")
print("Proceso de inventario finalizado.")
print("======================================")
