# Algoritmo de descuento en compra

valorC = float(input("Valor de compra: "))
frecuencia = int(input("Cliente frecuente (veces que ha comprado): "))

if valorC >= 100000:
    print("Tiene descuento")

    if frecuencia > 5:
        desc = valorC * 0.20
    else:
        desc = valorC * 0.10

    valorC = valorC - desc

else:
    print("No hay descuento")

print("El total a pagar es", valorC)