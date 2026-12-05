from Operaciones import suma
from Operaciones import resta
from Operaciones import multiplicacion
from Operaciones import division


print("******Calculadora*********")

numero1 = int(input("Ingresa un número"))
numero2 = int(input("Ingresa un número"))

operacion = 1
while operacion != 0 :
    print("***Menú de opciones***")
    print("1 - Suma")
    print("2 - Resta")
    print("3 - Multiplicacion")
    print("4 - Division")
    print("5 - sumatoria")
    print("0 - Salir")
    operacion = int(input("Elije una operación"))    

    if operacion == 1:
        resultado = suma.suma(numero1,numero2)
        print("La suma de los numeros es:",resultado)
    elif operacion == 2:
        resultado = resta.resta(numero1, numero2)
        print("La resta de los numeros es:",resultado)
    elif operacion == 3:
        resultado = multiplicacion.multiplicar(numero1, numero2)
        print("La multiplicacion de los numeros es:",resultado)
    elif operacion == 4:
        resultado = division.dividir(numero1, numero2)
        print("El resultado de la division es:",resultado)
    
    
    
    
    
    
    
    
    