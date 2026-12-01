# Inventario: [codigo, nombre, stock actual, stock minimo]
inventario = [
    [101, "Cuaderno", 30, 2],
    [102, "Borrador", 20, 4],
    [103, "Esfero", 40, 6],
    [104, "Lapiz", 24, 8],
    [105, "Caja de colores", 80, 16]
]


# Funcion para procesar la solicitud de un articulo
def procesar_solicitud(articulo, cantidad_solicitada):
    codigo, nombre, stock_actual, stock_minimo = articulo

    if cantidad_solicitada <= 0:
        print("La cantidad debe ser mayor que cero.")
        return

    if cantidad_solicitada > stock_actual:
        print(f"No hay suficientes unidades de {nombre}.")
        print(f"Stock disponible: {stock_actual}.")
        return

    stock_restante = stock_actual - cantidad_solicitada
    articulo[2] = stock_restante

    print("\nArticulo:", nombre)
    print("Codigo:", codigo)
    print("Unidades solicitadas:", cantidad_solicitada)
    print("Stock restante:", stock_restante)

    if stock_restante < stock_minimo:
        print("El stock esta por debajo del limite minimo.")
        print("Se deben solicitar 50 unidades de", nombre, "para reponer el inventario.")
    else:
        print("No se requiere reposicion.")


# Funcion para mostrar el inventario
def mostrar_inventario():
    print("\n--- INVENTARIO DE UTILES ESCOLARES ---")

    for codigo, nombre, stock_actual, stock_minimo in inventario:
        print("Codigo:", codigo, "| Articulo:", nombre,
              "| Stock:", stock_actual,
              "| Minimo:", stock_minimo)


# Programa principal
mostrar_inventario()

nombre_buscado = input("\nEscriba el nombre del articulo: ").strip().casefold()

articulo_encontrado = None

for articulo in inventario:
    if articulo[1].casefold() == nombre_buscado:
        articulo_encontrado = articulo
        break

if articulo_encontrado is None:
    print("No se encontro ese articulo.")
else:
    try:
        cantidad = int(input("¿Cuantas unidades desea solicitar? "))
        procesar_solicitud(articulo_encontrado, cantidad)
        mostrar_inventario()

    except ValueError:
        print("Ingrese la cantidad como un numero entero.")
        