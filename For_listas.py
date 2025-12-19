# programa que calcula el numero de aprobados y reprobados de una lista
calificaciones = [10, 7, 5, 9, 6] #declaramos una lista de calificaciones
aprobados = 0 #declaramos una variable para el unmero de aprobados e incializamos en cero
reprobado = 0 #declaramos una variable para el unmero de reprobados e incializamos en cero
# declaramos una funcion para calcular el numero de alumnos aprobados y reprobados
def calificacion (calificaciones,aprobados,reprobado):
    for c in calificaciones: # empleamos un ciclo for para recorrer la lista hacemos uso de una variable para guardar los indices 
        if c >= 6: # si el valor del indice es mayor o igual a 6 entonces
           aprobados += 1 # aprobados aumenta 1 
        else:
           reprobado +=1 #reprobado aumenta 1
# mandamos a imprimir los resultados 
    print("alumnos aprobados :", aprobados)
    print("alumnos reprobados :", reprobado)
# main
calificacion(calificaciones,aprobados,reprobado)


