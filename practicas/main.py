import miModulo  ## puedo importar todo el modulo o solo una función específica, por ejemplo: from miModulo import nombre_completo
from miModulo import nombre_completo

# print(miModulo.nombre_completo("Diego", "Giraldo")) cuando imprimo todo el módulo
print(nombre_completo("Diego", "Giraldo"))  ## cuando importo solo la función, puedo llamarla directamente sin el prefijo del módulo.

#también puedo importar una función y darle un alias para usarla con otro nombre, 
# por ejemplo: from miModulo import nombre_completo as nombre

from miModulo import nombre_completo as nombre
print(nombre("Ana", "Martínez"))

#Importar módulos propios del lenguaje, por ejemplo: import math

##Módulo OS 
#El módulo os de Python permite automatizar muchas tareas del sistema operativo. 
# El módulo OS ofrece funciones para crear, cambiar directorio de trabajo, 
# eliminar directorios (carpetas), obtener su contenido y reconocer/cambiar 
# el directorio actual.

"""
import os

# crear directorio
os.mkdir('directory_name')
# cambiar el directorio actual
os.chdir('path')
# obtener el directorio actual
os.getcwd()
# eliminar directorio
os.rmdir()

"""

import sys
#print(sys.argv[0], argv[1],sys.argv[2])  # esta línea imprimirá: nombre_archivo argumento1 argumento2
print('Welcome {}. Enjoy  {} challenge!'.format(sys.argv[1], sys.argv[2]))