##Match/case##  

opcion = int(input("1. Saludar\n2. Ayuda\n0. Salir\nOpción: "))

match opcion:
    case 1:
        print("Hola usuario")
    case 2:
        print("Mostrando ayuda")
    case 0:
        print("Saliendo...")
    case _:
        print("Opción inválida")

nota = input("Ingrese nota (A, B, C, D, F): ").upper()
match nota:
    case "A":
        print("Excelente")
    case "B":
        print("Bueno")
    case "C":
        print("Regular")
    case "D":
        print("Deficiente")
    case "F":
        print("Reprobado")
    case _:
        print("Nota inválida")



#Dias
print ("//Dias//")
option=int(input("1. Lunes\n2. Martes\n3. Miercoles\n4. Jueves\n5. Viernes\n6. Sabado\n7. Domingo\n0. Salir\nOpción: "))

match option:
    case 1:
        print("Es lunes")
    case 2:
        print("Es martes")
    case 3:
        print("Es miércoles")
    case 4:
        print("Es jueves")
    case 5:
        print("Es viernes")
    case 6:
        print("Es sábado")
    case 7:
        print("Es domingo")
    case 0:
        print("Saliendo...")
    case _:
        print("Opción inválida")

##While##

i = 0
while i <= 5:
    print(i)
    i += 1

clave = "1234"
intento = ""

while intento != clave:
    intento = input("Ingrese la contraseña: ")

print("Acceso permitido")

#pedir numero  hasta que se escriba cero
numero = int(input("Ingrese un número (0 para salir): "))
while numero != 0:
    print(f"Número ingresado: {numero}")
    numero = int(input("Ingrese un número (0 para salir): "))
print("¡Has salido del programa!")

#sumar numersos hasta que se escriba cero
suma = 0
numero = int(input("Ingrese un número (0 para salir): "))
while numero != 0:
    suma += numero
    numero = int(input("Ingrese un número (0 para salir): "))
print(f"La suma total es: {suma}")

#validar edad hasta que sea valida
edad= 0
while edad != 40:
    edad = int(input("Ingrese su edad: "))
    if edad < 0 or edad > 120:
        print("Edad inválida, intente nuevamente.")
print("Edad válida, gracias por ingresar su edad.")

##ciclo for##

for i in range(1, 6):
    print(f"Vuelta {i}")

frutas = ["Manzana", "Pera", "Banano"]

for fruta in frutas:
    print(fruta)


suma = 0

for i in range(1, 101):
    suma += i

print(f"Suma: {suma}")



