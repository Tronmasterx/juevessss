opcion = 0

while opcion != 3:
    print("1. Saludar")
    print("2. Mostrar fecha")
    print("3. Salir")
    opcion = int(input("Elige una opción: "))

    if opcion == 1:
        print("Hola 👋")
    elif opcion == 2:
        print("Hoy es un buen día")



intentos = 0

while intentos < 3:
    clave = input("Clave: ")
    if clave == "python":
        print("Acceso correcto")
        break
    intentos += 1

if intentos == 3:
    print("Cuenta bloqueada")


