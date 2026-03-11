# Algoritmo para evaluar la nota final

nota_final = float(input("Escriba la nota final: "))

if nota_final > 3:
    print("Aprueba")
    
    if nota_final >= 4.5:
        print("El estudiante aprueba con honores")
    else:
        print("El estudiante aprueba")
else:
    print("El estudiante reprueba")