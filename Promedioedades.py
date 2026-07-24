def calcularpromedioDeEdad():
    cantidad_salones=int(input("digite la cantidad de salones "))
    suma_Edades=0
    for j in range(1,cantidad_salones+1):
        cantidad_alumnos=int(input("digite la cantidad de alumnos "))
        for i in range(1,cantidad_alumnos+1):
            Edad=float(input("digite la edad del alumno"))
            Suma_Edades =suma_Edades+Edad

    Promedio_Edades = Suma_Edades/cantidad_alumnos
    print(Promedio_Edades)
2
calcularpromedioDeEdad()