#Nombre del estuduante: Jaime Aldemar Pinilla Romero
#Grupo:213022_1025
#Pograma:Ingenieria en IA y ciencia de datos
#Código fuente:

#Creamos la matriz bidimensional con 4 recursos que seran llamados filas

Matriz_Equipo=[
    ["Ana Martinez", 8,8,9,8,9,], #fila 0
    ["Luis Gomez", 7,8,8,9,8,],   #fila 1
    ["Maria Lopez", 9,9,8,8,9,],  #fila 2
    ["Carlos Ruiz", 8,7,9,8,7,],  #fila 3
]

#Se implementa una funcion para procesar y clasificar sus datos
def Calcular_y_clasificar_jornada(fila):
    nombre= fila[0]
    suma_horas= sum(fila[1:])
    if suma_horas > 40:
        jornada= "Sobretiempo"
    else:
        jornada= "Horario estandar"
    return nombre, suma_horas, jornada

#Se crea un informe usando un bucle for para recorrer la matriz y aplicar la funcion a cada fila
for fila in Matriz_Equipo:
    nombre, suma_horas, jornada = Calcular_y_clasificar_jornada(fila)
    print(f"Nombre: {nombre}, Suma de horas: {suma_horas}, Jornada: {jornada}")