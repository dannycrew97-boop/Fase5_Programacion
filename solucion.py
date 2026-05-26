# ---------------------------------------------------
# PROGRAMA DE CLASIFICACIÓN DE COMPROMISO DE CLIENTES
# ---------------------------------------------------

# Matriz que almacena:
# [ID Cliente, Duración en segundos, Cantidad de clics]

sesiones = [
    ["C001", 250, 12],
    ["C002", 40, 1],
    ["C003", 120, 5],
    ["C004", 300, 15],
    ["C005", 55, 4]
]


# Función para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    # Clasificación Alta
    if duracion > 180 and clics > 8:
        return "Alto"

    # Clasificación Baja
    elif duracion < 60 or clics < 3:
        return "Bajo"

    # Clasificación Media
    else:
        return "Medio"


# Título del informe
print("INFORME DE COMPROMISO DE CLIENTES")
print("--------------------------------")


# Recorrer la matriz de sesiones
for sesion in sesiones:

    # Extraer datos de cada fila
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    # Llamar la función
    clasificacion = clasificar_compromiso(duracion, clics)

    # Mostrar resultados
    print("Cliente:", id_cliente)
    print("Clasificación:", clasificacion)
    print("--------------------------------")