'''

### ¿Qué es un módulo en Python? ###

Piensa en un programa grande.

Si todo el código estuviera en un solo archivo, sería muy difícil de leer, mantener o reutilizar.

Entonces Python permite dividir el código en archivos.

Cada archivo .py se llama módulo.

 En resumen...

Un módulo es un archivo de Python que contiene código reutilizable
(funciones, variables o clases) que podemos usar en otros programas.


como creo un modulo?
Para crear un módulo, simplemente crea un archivo con extensión .py y escribe tu código allí.

Ejemplo de calculadora
ejemplo utilidades.py


¿Para qué se usan los módulos?


Los módulos se usan para organizar el código, hacerlo más legible y reutilizable.

Al usar módulos, puedes importar solo lo que necesitas, lo que hace que tu programa sea más eficiente.
Además, los módulos permiten compartir código entre diferentes programas sin tener que copiar y pegar, 
lo que facilita el mantenimiento y la actualización del código.

programaVentas.py (2000 líneas)

clientes.py
pagos.py
reportes.py
main.py


### Tipos de módulos en Python ###

1. Módulos propios
Son los módulos que tú mismo creas para organizar tu código.

Calcular impuesto sobre ventas 

main.py
calculadora_precios.py
impuestos.py

como importar un modulo?

Forma 1: Importar el módulo completo
    Para importar un módulo, puedes usar la palabra clave import seguida del nombre del módulo.
    import calculadora_precios
    Luego puedes usar las funciones o variables del módulo utilizando la sintaxis módulo.función().
    import calculadora_precios
    precio_final = calculadora_precios.calcular_precio_final(100, 0.15)

Forma 2: Importar solo una función específica

    Tambien puedes importar solo una función específica del módulo usando from...import.

2. Módulos estándar

Python viene con una biblioteca estándar que incluye muchos módulos útiles para realizar tareas comunes, 
como trabajar con archivos, manejar fechas, realizar operaciones matemáticas, etc. 
Podemos tener muchas funciones en este modulo y podemos importalas por separado

Ejemplo:
import math
print(math.sqrt(16))  # Imprime 4.0

from math import sqrt
print(sqrt(16))  # Imprime 4.0

Forma 3: Importar un módulo con un alias (renombrar el módulo)

 Ejemplo:
import math as m
print(m.sqrt(16))  # Imprime 4.0

from math import sqrt as raiz

Modulos importantes en Python:


- math: Funciones matemáticas
- datetime: Manejo de fechas y horas
- os: Interacción con el sistema operativo
- sys: Acceso a variables y funciones del sistema
- random: Generación de números aleatorios
- Statistics: Funciones estadísticas
- csv: Manejo de archivos CSV
- re: Expresiones regulares
- json: Manejo de datos en formato JSON

////////////////////////////////////////

### Modulo math: Funciones matemáticas ###

import math
print(math.pi)           # 3.141592653589793, constante pi
print(math.sqrt(2))      # 1.4142135623730951, raíz cuadrada
print(math.pow(2, 3))    # 8.0, potencia
print(math.floor(9.81))  # 9, redondeo hacia abajo
print(math.ceil(9.81))   # 10, redondeo hacia arriba
print(math.log10(100))   # 2, logaritmo base 10

help()


También podemos importar múltiples funciones:

from math import pi, sqrt, pow, floor, ceil, log10
print(pi)                 # 3.141592653589793
print(sqrt(2))            # 1.4142135623730951
print(pow(2, 3))          # 8.0
print(floor(9.81))        # 9
print(ceil(9.81))         # 10
print(math.log10(100))    # 2

Si quiero importar todas las funciones del modulo podemos hacerlo con *. 
from math import *

### Módulo random: Generación de números aleatorios ###
import random
print(random.random())    # Número aleatorio entre 0.0 y 1.0
print(random.randint(1, 10))  # Número entero aleatorio entre 1 y 10
print(random.choice(['manzana', 'banana', 'cereza']))  # Elige aleatoriamente una fruta de la lista

### Módulo datetime: Manejo de fechas y horas ###
import datetime
print(datetime.datetime.now())  # Fecha y hora actual


fecha.year
fecha.month
fecha.day
fecha.hour
fecha.minute
fecha.second

### módulo statistics: Funciones estadísticas ###

from statistics import * # importar todo del módulo statistics
ages = [20, 20, 4, 24, 25, 22, 26, 20, 23, 22, 26]
print(mean(ages))       # ~22.9 muestra la media de las edades (promedio)
print(median(ages))     # 23 muestra la mediana de las edades (la edad que está en el medio cuando las edades están ordenadas)
print(mode(ages))       # 20 muestra la moda de las edades (la edad que más se repite)
print(stdev(ages))      # ~2.3 muestra la desviación estándar de las edades (qué tan dispersas están las edades alrededor de la media)


### Módulo os: Interacción con el sistema operativo ###

Python tiene un módulo llamado os que permite interactuar con el sistema operativo desde el código.
El módulo OS ofrece funciones para crear, cambiar directorio de trabajo, eliminar directorios (carpetas),
 obtener su contenido y reconocer/cambiar el directorio actual.

import os
print(os.getcwd())  # Muestra el directorio de trabajo actual
print(os.listdir())  # Muestra los archivos y carpetas en el directorio actual
for archivo in os.listdir():
    print(archivo)
os.mkdir('nueva_carpeta')  # Crea una nueva carpeta llamada 'nueva_carpeta'
os.rename('nueva_carpeta', 'carpeta_renombrada')  # Renombra la carpeta a 'carpeta_renombrada'
os.remove('archivo.txt')  # Elimina un archivo llamado 'archivo.txt'


### Modulo sys: Acceso a variables y funciones del sistema ###
Cuando ejecutas un programa en Python, realmente el programa se está ejecutando dentro del sistema de Python.
El módulo sys permite interactuar con el intérprete de Python. sys permite obtener información o controlar 
cómo se está ejecutando Python.

import sys

print(sys.version)  # Muestra la versión de Python que estás usando
print(sys.platform)  # Muestra el sistema operativo en el que estás ejecutando Python
print(sys.path)      # Muestra las rutas donde Python busca los módulos para importar


import sys

nombre = sys.argv[1]
edad = sys.argv[2]

print("Hola", nombre)
print("Tu edad es", edad)



'''