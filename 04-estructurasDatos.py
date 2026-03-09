'''LISTAS (list)
Una lista es una estructura que sirve para guardar muchos
 datos en una sola variable.


# En vez de hacer esto:

nombre1 = "Ana"
nombre2 = "Luis"
nombre3 = "Pedro"'''

# Podemos hacer esto:
nombres = ["Ana", "Luis", "Pedro"]

### Todo queda organizado en una sola variable.


'''Características importantes

Las listas en Python son:

    Ordenadas → Cada elemento tiene posición
    Modificables → Se pueden cambiar
    Permiten repetidos → Puede haber valores iguales


# Podemos acceder a cada elemento de la lista usando su posición (índice)
# Cada elemento tiene un índice (posición), que empieza en 0: '''

print(nombres[0])  # Imprime "Ana"

# Podemos modificar un elemento de la lista:

nombres[1] = "Carlos"
print(nombres)  # Imprime ["Ana", "Carlos", "Pedro"]

# Podemos agregar nuevos elementos a la lista:

nombres.append("María")
print(nombres)  # Imprime ["Ana", "Carlos", "Pedro", "María"]

# Podemos eliminar elementos de la lista:

nombres.remove("Pedro")
print(nombres)  # Imprime ["Ana", "Carlos", "María"]

### Las listas son muy útiles para organizar y manipular 
# datos de manera eficiente.

# Ejemplo completo:

nombres = ["Ana", "Luis", "Pedro"]

print("Lista original:", nombres)

# Agregar un elemento
nombres.append("María")

print("Después de agregar:", nombres)

# Eliminar un elemento
nombres.remove("Luis")

print("Después de eliminar:", nombres)

# Mostrar un elemento
print("Primer nombre:", nombres[0])


###Operaciones básicas con listas

# Longitud (tamaño)

print(len(nombres))  # Imprime el número de elementos en la lista

# Cambiar un valor
nombres[1] = "Carlos"


# Recorrer con for
for nombre in nombres:
    print(nombre)

###TUPLAS en Python (tuple)###

'''Una tupla es muy parecida a una lista, porque también 
guarda varios datos en una sola variable.

La diferencia más importante es:

Una tupla NO se puede modificar.

Una vez creada, no puedes cambiarla.'''

# Ejemplo de tupla:

colores = ("Rojo", "Verde", "Azul")
print(colores)  # Imprime ("Rojo", "Verde", "Azul")

# Intentar modificar una tupla dará error:

#colores[0] = "Amarillo"  # Esto dará un error porque 
#las tuplas no se pueden modificar


'''¿Por qué existen las tuplas?

 “¿Para qué usar tuplas si existen listas?”

Las tuplas sirven cuando:

    -Los datos no deben cambiar
    -Quieres evitar errores
    -Necesitas más seguridad
    -Quieres mejor rendimiento

Ejemplo real:

    -Coordenadas GPS
    -Fecha de nacimiento
    -Configuración del sistema

Son datos “fijos”.'''

# Ejemplo de uso de tupla:

estudiante = ("Carlos", 21, "Ingeniería")

print("Datos:", estudiante)

print("Nombre:", estudiante[0])
print("Edad:", estudiante[1])
print("Carrera:", estudiante[2])

print("Cantidad de datos:", len(estudiante))

# Recorrer una tupla con for:

colores = ("Rojo", "Verde", "Azul")

for color in colores:
    print(color)


###Convertir entre lista y tupla

    #Tupla → Lista (para modificar)


tupla = (1, 2, 3)

lista = list(tupla)

lista.append(4)

print(lista)  # Imprime [1, 2, 3, 4]

    #Lista → Tupla (para proteger)

lista = [1, 2, 3]

tupla = tuple(lista)

print(tupla)  # Imprime (1, 2, 3)

#Ejemplo completo:

notas = (5, 4.2, 4.3)

for nota in notas:
    print(nota)

nota1, nota2, nota3 = notas
promedio = (nota1 + nota2 + nota3) / 3

print("Promedio:", promedio)

datos = ("Daniel" , "53235523", "Daniel@gmail.com")
print("Datos ordenados:", sorted(datos))


###DICCIONARIOS en Python (dict)###

'''Un diccionario sirve para guardar información usando:

    una CLAVE
    y un VALOR

Es decir:

Cada dato tiene un “nombre” y un “contenido”.

Ejemplo de la vida real:

nombre → Juan
edad → 20
ciudad → Bogotá

Eso en Python es un diccionario.

### Ejemplo de diccionario:
'''
persona = {
    "nombre": "Juan",
    "edad": 20,
    "ciudad": "Bogotá"
    }

#  Cómo acceder a los datos

print(persona["nombre"])  # Imprime "Juan"
print(persona["edad"])    # Imprime 20
print(persona["ciudad"])  # Imprime "Bogotá"


#  Otro ejemplo:
estudiante = {
    "nombre": "Ana",
    "edad": 19,
    "carrera": "Ingeniería",
    "promedio": 4.3
}

print("Datos del estudiante:")

print("Nombre:", estudiante["nombre"])
print("Edad:", estudiante["edad"])
print("Carrera:", estudiante["carrera"])
print("Promedio:", estudiante["promedio"])

estudiante["edad"] = 20
estudiante["semestre"] = 3

print("\nDatos actualizados:")
print(estudiante)


### Agregar, modificar y eliminar###

# Agregar un nuevo dato
estudiante["correo"] = "ana@gmail.com"

# Modificar un dato existente

estudiante["promedio"] = 4.5

# Eliminar un dato
del estudiante["edad"]

### Recorrer un diccionario 
    
#claves

for clave in estudiante:
    print(clave)

 #valores

for valor in estudiante.values():
    print(valor)    

#claves y valores
for clave, valor in estudiante.items():
    print(clave, ":", valor)


###Comprobar si una clave existe
if "nombre" in estudiante:
    print("Existe")



### CONJUNTOS en Python (set) ###

'''Un set (conjunto) es una estructura que guarda datos, pero con estas reglas:

    No tiene orden
    No permite repetidos
    Sí se puede modificar

Es decir:

No hay posiciones (0, 1, 2…)

Cada valor aparece una sola vez'''

#Ejemplo de conjunto:
numeros = {1, 2, 3, 4, 5}

'''Los sets se usan cuando necesitas:

    Eliminar duplicados
    Verificar rápidamente si algo existe
    Comparar grupos

Ejemplos reales:

Correos sin repetir

Códigos únicos

Listas limpias'''


## Set vacío

## Esto es un error común:

conjunto_vacio = {}  # Esto crea un diccionario vacío, no un conjunto
conjunto_vacio = set()  # Esto sí crea un conjunto vacío


### Ejemplo completo explicado

numeros = {1, 2, 3, 3, 4, 5, 5}

print("Set original:", numeros)

numeros.add(6)
print("Después de agregar:", numeros)

numeros.remove(2)
print("Después de eliminar:", numeros)

print("¿Existe 4?", 4 in numeros)

### Operaciones especiales con sets


### Unión (juntar)

a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)  # Imprime {1, 2, 3, 4, 5}

### Intersección (lo que tienen en común)
print(a & b)  # Imprime {3}
### Diferencia (lo que no tienen en común)
print(a - b)  # Imprime {1, 2}
print(b - a)  # Imprime {4, 5}

### Convertir lista → set → lista (quitar repetidos)

lista = [1, 2, 2, 3, 4, 4, 5]

sin_repetidos = list(set(lista))

print(sin_repetidos)  # Imprime [1, 2, 3, 4, 5]


