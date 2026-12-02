# # PROBLEMA 1 - NIVEL DE COMPROMISO DE CLIENTES
# Curso: Fundamentos de Programación

# Funcion para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Funcion principal
def main():

    # Matriz con los datos de las sesiones
    sesiones = [
        [101, 350, 25],
        [102, 180, 12],
        [103, 90, 5],
        [104, 420, 35],
        [105, 45, 2],
        [106, 60, 3]
    ]

    # Mostrar informe de resultados
    print("\n===== INFORME DE COMPROMISO DE CLIENTES =====")
    print("---------------------------------------------")
    print("ID DEL CLIENTE       NIVEL DE COMPROMISO")
    print("---------------------------------------------")

    for sesion in sesiones:

        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<21} {nivel}")

    print("---------------------------------------------")
    print("Total de sesiones evaluadas:", len(sesiones))


# Ejecutar programa
if __name__ == "__main__":
    main()
