"""
• Santiago Ospina Sabogal
• 213022_626
• Ingeniería de Sistemas
• Fase 5 - Evaluación Final POA
• Código Fuente: autoría propia
Problema 3: Se dispone de una matriz que contiene información de inventario,
con el siguiente formato:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]

Se requiere desarrollar una herramienta que determine qué artículos necesitan
ser reabastecidos.

•Crear una matriz con al menos 5 artículos.
•Implementar una función que determine la cantidad exacta a pedir para cada artículo.
•Si el stock actual es menor que el stock mínimo requerido, la cantidad a pedir será:
 Stock mínimo requerido - Stock actual
•Si el stock actual es mayor o igual al stock mínimo, la cantidad a pedir será cero.
•Mostrar una lista con el nombre de cada artículo y la cantidad exacta que debe ser solicitada.
"""
#Matriz de inventario, cada fila es un artículo: [código, nombre, stock actual, stock mínimo requerido]
#el stock actual empieza en 0 porque lo ingresa el usuario más adelante
inventario=[
    ["A001", "Cuaderno", 0, 20],
    ["A002", "Lapicero", 0, 30],
    ["A003", "Borrador", 0, 15],
    ["A004", "Regla", 0, 10],
    ["A005", "Marcador", 0, 12]
]

#FUNCIÓN
def calcular_pedido(stock_actual, stock_minimo):
    """Calcula la cantidad exacta que se debe pedir de un artículo."""
    if stock_actual < stock_minimo: #si hay menos unidades de las requeridas, se pide la diferencia
        return stock_minimo - stock_actual
    else: #si el stock es mayor o igual al mínimo no se pide nada
        return 0

#Variables
total_pedir=0
articulos_reabastecer=0

#ENTRADA DE DATOS
for fila in range(len(inventario)): #bucle for que recorre cada fila de la matriz, uso len para que funcione si se agregan más artículos
    print(f"Artículo número {fila+1} de {len(inventario)}: {inventario[fila][1]} (código {inventario[fila][0]})")
    while True: #bucle while que repite la pregunta hasta que se ingrese un número válido
        try:
            existencia=int(input(f"Ingrese el número de {inventario[fila][1]} existente en el inventario actualmente: "))
            if existencia >= 0:
                inventario[fila][2]=existencia #guarda la cantidad ingresada en la columna 2 (stock actual) de la matriz
                break
            print("Por favor, ingrese un número mayor o igual a 0.")
        except ValueError: #si se ingresan letras, decimales o se deja vacío, se muestra el error y se vuelve a preguntar
            print("La cantidad ingresada no es un dato válido.")

#PROCESAMIENTO Y RESULTADOS
print("##############")
print("Resultados del inventario:")
for fila in range(len(inventario)):
    nombre=inventario[fila][1] #columna 1 de la fila: nombre del artículo
    stock_actual=inventario[fila][2] #columna 2: stock actual ingresado por el usuario
    stock_minimo=inventario[fila][3] #columna 3: stock mínimo requerido
    cantidad=calcular_pedido(stock_actual, stock_minimo) #llama a la función y guarda la cantidad a pedir
    print(f"- {nombre}: hay {stock_actual} unidades (mínimo {stock_minimo}) -> pedir {cantidad} unidades")
    total_pedir+=cantidad #acumulador del total de unidades a pedir
    if cantidad > 0:
        articulos_reabastecer+=1 #contador de artículos que necesitan reabastecimiento

print("##############")
print(f"Artículos que necesitan reabastecimiento: {articulos_reabastecer} de {len(inventario)}")
print(f"Total de unidades a pedir: {total_pedir}")
