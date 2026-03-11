# Algoritmo de acceso

usuario = input("Ingrese su usuario: ")
clave = input("Ingrese su clave: ")

usua1 = "Pau"
clave1 = "4894"

if usuario == usua1 and clave == clave1:
    edad = int(input("Ingrese su edad: "))
    
    if edad >= 18:
        print("Acceso permitido")
    else:
        print("Acceso denegado")
else:
    print("Acceso denegado")