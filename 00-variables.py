#print("hola mundo!")

"""
esto tambien
un comentario 
pero en varias lineas.
"""

# Variables in Python

first_name = 'Diego'
last_name = 'Giraldo'
country = 'Colombia'
city = 'Bogotá'
age = 42
is_teacher = True
skills = ['HTML', 'CSS', 'JS', 'React', 'Python']
person_info = {
    'firstname': 'Diego',
    'lastname': 'Giraldo',
    'country': 'Colombia',
    'city': 'Bogotá'
}

# Printing the values stored in the variables

print('First name:', first_name)
print('First name length:', len(first_name))
print('Last name: ', last_name)
print('Last name length: ', len(last_name))
print('Country: ', country)
print('City: ', city)
print('Age: ', age)
print('Teacher: ', is_teacher)
print('Skills: ', skills)
print('Person information: ', person_info)

# Declarar varias variables en una sola línea

first_name, last_name, country, age, is_teacher = 'Diego', 'Giraldo', 'Colombia', 42, True

print(first_name, last_name, country, age, is_teacher)
print('First name:', first_name)
print('Last name: ', last_name)
print('Country: ', country)
print('Age: ', age)
print('Teacher: ', is_teacher)