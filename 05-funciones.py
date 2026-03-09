'''FUNCIONES en Python'''

# Una función es un bloque de código que realiza una tarea específica y se puede reutilizar.

# Definir una función

def saludar():
    print("¡Hola, bienvenido a Python!")    

saludar()


# Función con parámetros

def saludar_persona(*nombres):
    for nombre in nombres:
        print(f"¡Hola {nombre}, bienvenido a Python!")
saludar_persona("Juan", "Ana", "Carlos")


# Función con retorno
def sumar(a, b):
    return a + b

resultado = sumar(5, 3)
print("El resultado de la suma es:", resultado)

# Función con múltiples parámetros y retorno
def calcular_area_rectangulo(base, altura):
    area = base * altura
    return area

resultado_area= calcular_area_rectangulo(10, 8)
print("El área del rectángulo es:", resultado_area)

# Llamar a la función y almacenar el resultado
resultado = calcular_area_rectangulo(5, 3)
print("El resultado del área es:", resultado)

# Función con parámetros opcionales
def saludar_persona(nombre="Capullo", edad=None):
    if edad is not None:
        print(f"¡Hola {nombre}, tienes {edad} años!")
    else:
        print(f"¡Hola {nombre}, bienvenido a Python!")
saludar_persona("Juan", 20)
saludar_persona("Ana")
saludar_persona()  # Usará el valor por defecto "Capullo" y no mostrará la edad

# Función con parámetros variables
def sumar_numeros(*numeros):
    total = sum(numeros)
    return total
resultado = sumar_numeros(1, 2, 3, 4, 5)
print("El resultado de la suma es:", resultado)

# Función con parámetros de palabra clave variables
def mostrar_info(**info):
    for clave, valor in info.items():
        print(f"{clave}: {valor}")
mostrar_info(nombre="Juan", edad=20, ciudad="Bogotá")


