
# PROBLEMA 5 - FASE 5
# Fundamentos de Programacion - UNAD
# Registro y clasificacion de horas laborales

# 1. Definir la constante del limite de horas semanales
LIMITE_HORAS = 40

# 2. Crear la matriz con los datos de los recursos
# Cada fila contiene: Nombre, Lunes, Martes, Miercoles, Jueves, Viernes

recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 8, 8],
    ["Laura", 7, 8, 8, 8, 7],
    ["Andres", 8, 9, 9, 8, 9]
]

# 3. Crear una funcion para calcular y clasificar la jornada laboral

def calcular_jornada(recurso):

    # Obtener el nombre del recurso
    nombre = recurso[0]

    # Sumar las horas trabajadas durante los cinco dias
    total_horas = sum(recurso[1:6])

    # Clasificar la jornada segun el total de horas
    if total_horas > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    # Retornar los resultados
    return nombre, total_horas, clasificacion


# 4. Recorrer la matriz y mostrar los resultados

print("==============================================")
print("       INFORME DE HORAS LABORALES")
print("==============================================")

for recurso in recursos:

    # Llamar a la funcion para obtener los resultados
    nombre, total, clasificacion = calcular_jornada(recurso)

    # Mostrar la informacion de cada recurso
    print("Recurso:", nombre)
    print("Total de horas semanales:", total)
    print("Clasificacion:", clasificacion)
    print("----------------------------------------------")

print("Fin del informe.")
