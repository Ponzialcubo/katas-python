# 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias
# de cada letra en la cadena. Los espacios no deben ser considerados.
def contar_letras(cadena_texto):
    mi_diccionario = {}
    for letra in cadena_texto:
        if letra != " ":
            if letra in mi_diccionario:
                mi_diccionario[letra] += 1
            else:
                mi_diccionario[letra] = 1
    return mi_diccionario

texto = "Hola mi nombre es Sergio, estudio DAM"
resultado = contar_letras(texto)
print(resultado)


# 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map()
lista_numeros = [1, 2, 3, 4, 5]
dobles = list(map(lambda x: x * 2, lista_numeros))
print(dobles)


# 3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe
# devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.
def buscar_palabras(lista_palabras, objetivo):
    return list(filter(lambda palabra: objetivo in palabra, lista_palabras))

deportes = ["futbol", "baloncesto", "golf", "tenis", "atletismo", "futbolin", "futbolista" ]
objetivo = "futbol"

resultado = buscar_palabras(deportes, objetivo)
print(resultado)


# 4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map()
def calcular_diferencias_absolutas (lista1, lista2):
    return list(map(lambda x, y: abs(x - y), lista1, lista2))
numeros_lista1 = [5, 20, 13, 23, 18]
numeros_lista2 = [14, 7, 8, 20, 19]
diferencias_absolutas = calcular_diferencias_absolutas(numeros_lista1, numeros_lista2)
print(diferencias_absolutas)


# 5. Ecribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado, que por
# defecto es 5. La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual
# que nota aprobado. Si es así, el estado será "aprobado", de lo contrario, será "suspenso". La función debe devolver
# una tupla que contenga la media y el estado.
def evaluar_notas(notas, nota_para_aprobar = 5):
    media = sum(notas) / len(notas)
    estado = "aprobado" if media >= nota_para_aprobar else "suspenso"
    return (media, estado)
notas_matematicas = [7, 9, 10, 6, 8]
resultado1 = evaluar_notas(notas_matematicas)
print(resultado1)
notas_lengua = [6, 4, 2, 5, 3]
resultado2 = evaluar_notas(notas_lengua)
print(resultado2)
notas_modificadas_notable = [7,9,8,10,8]
resultado3 = evaluar_notas(notas_modificadas_notable, 7)
print(resultado3)


# 6. Escribe una función que calcule el factorial de un número de manera recursiva.
def calculo_factorial (n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * calculo_factorial(n - 1)
print(calculo_factorial(0))
print(calculo_factorial(1))
print(calculo_factorial(2))
print(calculo_factorial(3))
print(calculo_factorial(4))
print(calculo_factorial(5))


# 7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map()
def convertidor_tuplas_a_strings (lista_tuplas):
    return list(map(str, lista_tuplas))

tuplas = [(1, 3, 5), (2, 4, 6), ("a", "b", "c")]
strings = convertidor_tuplas_a_strings(tuplas)
print(strings)


# 8. Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico
# o intenta dividir por cero, maneja esas excepciones de manera adecuada. Asegúrate de mostrar un mensaje
# indicando si la división fue exitosa o no.
def dividir_numeros():
    try:
        numero1= float(input("Introduce el primer numero: "))
        numero2= float(input("Introduce el segundo numero: "))
        
        resultado = numero1 / numero2
        resultado_redondeado = round(resultado, 2)
        
        print(f"Division realizada con exito: {numero1} / {numero2} = {resultado_redondeado}")
    except ValueError:
        print("Error: Has introducido un valor no numerico.")
    except ZeroDivisionError:
        print(f"Error, el numero divisor {numero2} no puede ser 0")
    except Exception as e:
        print(f"Error inesperado: {e}")
    else:
        print("La operacion se ha realizado sin error...")
    finally:
        print("Fin del programa...")
        
dividir_numeros()


# 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista
# excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre",
# "Serpiente Pitón", "Cocodrilo", "Oso"].Usa la función filter()
def filtrar_mascotas_permitidas(mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda mascota: mascota not in prohibidas, mascotas))
filtrar_mascotas = ["Perro", "Gato", "Mapache", "Tigre", "Pajaro", "Hamster", "Oso"]
mascotas_permitidas = filtrar_mascotas_permitidas(filtrar_mascotas)
print(mascotas_permitidas)


# 10. Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una
# excepción personalizada y maneja el error adecuadamente.
class ListaVaciaError(Exception):
    def __init__(self, mensaje = "La lista esta vacia. No se puede calcular el promedio..."):
        self.mensaje = mensaje
        super().__init__(self.mensaje)
def calcular_promedio(lista_numeros):
    if len(lista_numeros) == 0:
        raise ListaVaciaError()
    return sum(lista_numeros) / len(lista_numeros)
def promedio_con_manejo(lista_numeros):
    try:
        promedio = calcular_promedio(lista_numeros)
        print(f"El promedio es: {promedio}")
        return promedio
    except ListaVaciaError as e:
        print(f"Error: {e}")
        return None
    
lista1 = [10, 20, 30, 40]
promedio_con_manejo(lista1)    

lista2 = []
promedio_con_manejo(lista2)


# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un
# valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones
# adecuadamente.
def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0:
                raise ValueError("La edad no puede ser negativa")
        elif edad > 120:
                raise ValueError("La edad no puede ser superior a 120 años")
        print(f"Tu edad es: {edad} años.")
        return edad
    except ValueError as e:
        if "invalid literal" in str(e):
            print("Error: Debes introducir un numero valido.")
        else:
            print(f"Error: {e}")
        return None
    except Exception as e:
        print(f"Error inesperado {e}")
        return None
pedir_edad()


# 12. Genera una función que al recibir una frase devuelva una lista con la longitud de cada palabra. Usa la función map()
def longitud_palabras(frase):
    palabras = frase.split()
    lista_contador = list(map(len, palabras))
    return lista_contador

frase1 = "Este es el ejercicio numero 12"
resultado = longitud_palabras(frase1)
print(f"Longitud de cada palabra: {resultado}")


# 13. Genera una función la cual, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en
# mayúsculas y minúsculas. Las letras no pueden estar repetidas .Usa la función map()

def diferenciar_caracteres(conjunto):
    set_del_conjunto = set(conjunto)
    tupla_caracteres = list(map(lambda letra: (letra.upper(), letra.lower()), set_del_conjunto))
    return tupla_caracteres

caracteres = "ABdDEfFC"
resultado = diferenciar_caracteres(caracteres)
print(f"Lista de tuplas de las letras 'mayusculas-minusculas', {resultado}")


# 14. Crea una función que retorne las palabras de una lista de palabras que comience con una letra en especifico. Usa la
# función filter()
def comienzo_letra (lista, letra):
    return list(filter(lambda x: x.startswith(letra), lista))
lista_probar = ["Hola", "Mundo", "Ejercicio", "Numero", "Catorce"]
prueba = comienzo_letra(lista_probar, "E")
print(prueba)


# 15. Crea una función lambda que sume 3 a cada número de una lista dada.
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
resultado_suma = list(map(lambda x: x + 3, lista))
print(f"La lista tras la suma es: {resultado_suma}")


# 16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de
# todas las palabras que sean más largas que n. Usa la función filter()
def filtrado_palabras_en_frase (cadena, n):
    separador_limpiador = cadena.replace(".", "").replace("-", "").replace("!", "").replace(",", "").split()
    lista_palabras = list(filter(lambda x: len(x) > n, separador_limpiador))
    return lista_palabras

cadena_texto = "Hola mundo, este es el ejercicio numero dieciseis"
mayor_que_n = 5
utilizo_funcion = filtrado_palabras_en_frase(cadena_texto, mayor_que_n)
print(f"Lista de palabras largas: {utilizo_funcion}")


# 17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2]
# corresponde al número quinientos setenta y dos (572). Usa la función reduce()
from functools import reduce
def numero_con_reduce (lista):
    return reduce(lambda x, y: x * 10 + y, lista)

lista = [5, 7, 2]
resultado = numero_con_reduce(lista)
print(f"El resultado para la lista {lista} es: {resultado}")


# 18. Escribe un programa en Python que cree una lista de diccionarios que contenga información de estudiantes
# (nombre, edad, calificación) y use la función filter para extraer a los estudiantes con una calificación mayor o igual a
# 90. Usa la función filter()
nombres = ["Ana", "Luis", "María", "Carlos", "Sofia"]
edades = [20, 22, 21, 23, 19]
calificaciones = [95, 87, 92, 78, 96]

estudiantes = [
    {"nombre": n, "edad": e, "calificacion": c}
    for n, e, c in zip(nombres, edades, calificaciones)
]
print(f"Todos los estudiantes: {estudiantes}")

estudiantes_superdotados = list(filter(lambda x: x["calificacion"] >= 90, estudiantes))
print(f"Lista de estudiantes con mas de un 90 en calificacion: {estudiantes_superdotados}")


# 19. Crea una función lambda que filtre los números impares de una lista dada.
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lista_impares = list(filter(lambda x: x % 2 == 1, lista))
print(f"La lista de numeros impares es: {lista_impares}")


# 20. Para una lista con elementos tipo integer y string obtén una nueva lista sólo con los valores int. Usa la función
# filter()
lista_mixta = [1, "hola", 3, "mundo", 5, "python", 7, 8, "fin"]
nueva_lista_enteros = list(filter(lambda x: isinstance(x, int), lista_mixta))
print(f"La nueva lista que contiene solo enteros es: {nueva_lista_enteros}")

# 21. Crea una función que calcule el cubo de un número dado mediante una función lambda
def numero_al_cubo(numero):
    operacion = lambda x: x ** 3
    return operacion(numero)

resultado = numero_al_cubo(5)
print(f"El resultado es: {resultado}")


# 22. Dada una lista numérica, obtén el producto total de los valores de dicha lista.Usa la función reduce() .
from functools import reduce
lista_numerica = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
operacion_reduce = reduce(lambda x,y: x * y, lista_numerica)
print(f"El producto de la lista es: {operacion_reduce}")


# 23. Concatena una lista de palabras.Usa la función reduce() .
from functools import reduce
lista_palabras = ["Este", "es", "el", "ejercicio", "numero", "veintitres"]

concatenacion_lista_espacios = reduce(lambda x, y: x + " " + y, lista_palabras)
concatenacion_lista_sin_espacios = reduce(lambda x, y: x + y, lista_palabras)
print(f"Esta es la cadena para la lista '{concatenacion_lista_espacios}' con espacios")
print(f"Esta es la cadena para la lista '{concatenacion_lista_sin_espacios}' sin espacios")


# 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce() .
from functools import reduce
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
operacion_diferencia = reduce(lambda x,y : x - y, lista)
print(f"El resultado de restar todos los valores de la lista es: {operacion_diferencia}")


# 25. Crea una función que cuente el número de caracteres en una cadena de texto dada.
def contador_caracteres(cadena):
    total_con_espacios = len(cadena)
    total_sin_espacios = len(cadena.replace(" ",""))
    return total_con_espacios, total_sin_espacios
cadena = "Hola mundo, este es el ejercicio numero 25"
total, sin_espacios = contador_caracteres(cadena)
print(f"Total caracteres con espacios: {total} \nTotal caracteres sin espacios: {sin_espacios}")


# 26. Crea una función lambda que calcule el resto de la división entre dos números dados.
operacion_resto = lambda x, y: x % y
resultado = operacion_resto(10, 3)
print(f"El resto de dividir 10 / 3 es: {resultado}")


# 27. Crea una función que calcule el promedio de una lista de números.
def promedio_funcion(lista):
    suma_total = reduce(lambda x, y: x + y, lista)
    cantidad_numeros = len(lista)
    return suma_total / cantidad_numeros

lista = [1, 2, 3, 4, 5]
resultado = promedio_funcion(lista)
print(f"El promedio para la lista es: {resultado}")

def funcion_sencilla(lista):
    return sum(lista) / len(lista)
resultado2 = funcion_sencilla(lista)
print(f"El promedio usando la funcion sencilla es: {resultado2}")


# 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.
def buscar_elemento_repetido(lista):
    elemento_visto = set()
    for elemento in lista:
        if elemento in elemento_visto:
            return elemento
        elemento_visto.add(elemento)
    return None

lista = [1, 2, 3, 4, 1, 2]
resultado = buscar_elemento_repetido(lista)
print(f"Buscando el primer elemento repetido... '{resultado}'")


# 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el
# carácter '#', excepto los últimos cuatro.
def enmascarar(variable):
    texto = str(variable)
    if len(texto) <= 4:
        return texto
    else:
        caracteres_no_enmascarar = texto[-4:]
        total_enmascarar = len(texto) - 4
        mascara = '#' * total_enmascarar
        return mascara + caracteres_no_enmascarar
palabra_larga = enmascarar("Contraseña")    
print(f"Contraseña: 'enmascarando...' {palabra_larga}")
palabra_corta = enmascarar("Hola")
print(f"Hola: 'enmascarando...' {palabra_corta}")


# 30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras
# pero en diferente orden.
def comprobar_anagramas(palabra1, palabra2):
    return sorted(palabra1.lower()) == sorted(palabra2.lower())
palabra1= "ropa"
palabra2 = "paro"
resultado = comprobar_anagramas(palabra1,palabra2)
print(f"Comprobando palabras... {resultado}")


# 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego solicite un nombre para buscar en
# esa lista. Si el nombre está en la lista, se imprime un mensaje indicando que fue encontrado, de lo contrario, se
# lanza una excepción.
def buscar_nombre():
    nombres = input("Introduce nombres, separados por coma: ")
    lista_nombres = [nombre.strip() for nombre in nombres.split(",")]
    
    nombre_a_buscar = input("Introduce el nombre a buscar...")
    if nombre_a_buscar in lista_nombres:
        print(f"El nombre a buscar '{nombre_a_buscar}' fue encontrado en la lista")
    else:
        raise Exception(f"El nombre '{nombre_a_buscar}' no se encuentra en la lista")
try:
    buscar_nombre()
except Exception as e:
    print(f"Error: {e}")

# 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre completo en la lista y
# devuelve el puesto del empleado si está en la lista, de lo contrario, devuelve un mensaje indicando que la persona
# no trabaja aquí.
# 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre completo en la lista y
# devuelve el puesto del empleado si está en la lista, de lo contrario, devuelve un mensaje indicando que la persona
# no trabaja aquí.
empleados = [
    {"nombre": "Juan Pérez", "puesto": "Desarrollador"},
    {"nombre": "María García", "puesto": "Diseñadora"},
    {"nombre": "Carlos López", "puesto": "Gerente"},
    {"nombre": "Ana Martín", "puesto": "Analista"}
]

def buscar_empleado(nombre_completo, lista_empleados):
    for empleado in lista_empleados:
        if empleado["nombre"] == nombre_completo:
            return f"El empleado '{nombre_completo}', tiene el puesto de '{empleado['puesto']}'"
    return f"La persona '{nombre_completo}' no trabaja aqui" 

print(buscar_empleado("Carlos López", empleados))
print(buscar_empleado("Ana Bohueles", empleados))


# 33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.
lista1 = [1, 2, 3, 4, 5]
lista2 = [5, 4, 3, 2, 1]
resultado = list(map(lambda x, y: x + y, lista1, lista2))
print(f"La lista correspondiente a sumar los elementos de ambas listas es: {resultado}")


# 34. Crea la clase Arbol , define un árbol genérico con un tronco y ramas como atributos. Los métodos disponibles son:
# crecer_tronco , nueva_rama , crecer_ramas , quitar_rama e info_arbol . El objetivo es implementar estos métodos para
# manipular la estructura del árbol.
# Código a seguir:
# 1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
# 2. Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
# 3. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
# 4. Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
# 5. Implementar el método quitar_rama para eliminar una rama en una posición específica.
# 6. Implementar el método
# info_arbol para devolver información sobre la longitud del tronco, el número de ramas y las longitudes de las
# mismas.
# Caso de uso:
# 1. Crear un árbol.
# 2. Hacer crecer el tronco del árbol una unidad.
# 3. Añadir una nueva rama al árbol.
# 4. Hacer crecer todas las ramas del árbol una unidad.
# 5. Añadir dos nuevas ramas al árbol.
# 6. Retirar la rama situada en la posición 2.
# 7. Obtener información sobre el árbol.
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []
    def crecer_tronco(self):
        self.tronco += 1
    def nueva_rama(self):
        self.ramas.append(1)
    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]
    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            print(f"Posicion {posicion} invalida para quitar la rama")
    def info_arbol(self):
        info = (
            f"Longitud del tronco: {self.tronco}\n"
            f"Numero de ramas: {len(self.ramas)}\n"
            f"Longitud de las ramas: {self.ramas}"
        )
        return info
    
arbol = Arbol()
arbol.crecer_tronco()
arbol.nueva_rama()
arbol.crecer_ramas()
arbol.nueva_rama()
arbol.nueva_rama()
arbol.quitar_rama(2)
print(arbol.info_arbol())


# 36. Crea la clase UsuarioBanco ,representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta
# corriente. Proporciona métodos para realizar operaciones como retirar dinero, transferir dinero desde otro usuario y
# agregar dinero al saldo.
# Código a seguir:
# 1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta corriente mediante True y False .
# 2. Implementar el método retirar_dinero para retirar dinero del saldo del usuario. Lanzará un error en caso de no
# poder hacerse.
# 3. Implementar el método transferir_dinero para realizar una transferencia desde otro usuario al usuario actual.
# Lanzará un error en caso de no poder hacerse.
# 4. Implementar el método agregar_dinero para agregar dinero al saldo del usuario.
# Caso de uso:
# 1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
# PROYECTO LÓGICA: Katas de Python 3
# 2. Agregar 20 unidades de saldo de "Bob".
# 3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".
# 4. Retirar 50 unidades de saldo a "Alicia".
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad a retirar debe ser positiva.")
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene saldo suficiente para retirar {cantidad}.")
        self.saldo -= cantidad
        print(f"{self.nombre} ha retirado {cantidad}. Saldo actual: {self.saldo}")

    def transferir_dinero(self, desde_usuario, cantidad):
        if not self.cuenta_corriente or not desde_usuario.cuenta_corriente:
            raise ValueError("Ambos usuarios deben tener cuenta corriente para realizar la transferencia.")
        if cantidad <= 0:
            raise ValueError("La cantidad a transferir debe ser positiva.")
        if cantidad > desde_usuario.saldo:
            raise ValueError(f"{desde_usuario.nombre} no tiene saldo suficiente para transferir {cantidad}.")
        desde_usuario.saldo -= cantidad
        self.saldo += cantidad
        print(f"{desde_usuario.nombre} ha transferido {cantidad} a {self.nombre}.")
        print(f"Saldo {desde_usuario.nombre}: {desde_usuario.saldo}")
        print(f"Saldo {self.nombre}: {self.saldo}")

    def agregar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad a agregar debe ser positiva.")
        self.saldo += cantidad
        print(f"{self.nombre} ha agregado {cantidad}. Saldo actual: {self.saldo}")

# Caso de uso
sergio = UsuarioBanco("ponzi", 100, True)
ponzi = UsuarioBanco("sergio", 50, True)

sergio.agregar_dinero(20)               
ponzi.transferir_dinero(sergio, 10)   
ponzi.retirar_dinero(50)            


# 37. Crea una función llamada procesar_texto que procesa un texto según la opción especificada: contar_palabras ,
# reemplazar_palabras , eliminar_palabra . Estas opciones son otras funciones que tenemos que definir primero y llamar dentro
# de la función procesar_texto .
# Código a seguir:
# 1. Crear una función contar_palabras para contar el número de veces que aparece cada palabra en el texto. Tiene
# que devolver un diccionario.
# 2. Crear una función reemplazar_palabras para remplazar una palabra_original del texto por una palabra_nueva . Tiene
# que devolver el texto con el remplazo de palabras.
# 3. Crear una función eliminar_palabra para eliminar una palabra del texto. Tiene que devolver el texto con la palabra
# eliminada.
# 4. Crear la función procesar_texto que tome un texto, una opción(entre "contar", "reemplazar", "eliminar") y un
# número de argumentos variable según la opción indicada.
# Caso de uso:
# Comprueba el funcionamiento completo de la función procesar_texto
# 37.
def contar_palabras(texto):
    palabras = texto.split()
    contador = {}
    for palabra in palabras:
        palabra = palabra.lower()
        contador [palabra] = contador.get(palabra, 0) + 1
    return contador

def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto, palabra_a_eliminar):
    palabras = texto.split()
    palabras_filtradas = [p for p in palabras if p.lower() != palabra_a_eliminar.lower()]
    return ' '.join(palabras_filtradas)

def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        if len(args) != 2:
            raise ValueError("Para usar la opcion de 'reemplazar' se necesitan exactamente dos argumentos: 'palabra_original' y 'palabra_nueva'" )
        palabra_original, palabra_nueva = args
        return reemplazar_palabras(texto, palabra_original, palabra_nueva)
    elif opcion == "eliminar":
        if len(args) != 1:
            raise ValueError("Para 'eliminar' se necesita un argumento: palabra_a_eliminar ")
        palabra_a_eliminar = args[0]
        return eliminar_palabra(texto, palabra_a_eliminar)
    else:
        raise ValueError("Opcion no valida. Usa 'contar', 'reemplazar' o 'eliminar'.")
    
# Caso de uso
texto = "Hola mundo hola mundo mundo"

# Contar palabras
print("Contar palabras: ")
print(procesar_texto(texto, "contar"))

# Reemplazar palabra
print("\nReemplazar palabra 'mundo' por 'planeta':")
print(procesar_texto(texto, "reemplazar", "mundo", "planeta"))

# Reemplazar palabra
print("\nEliminar palabra 'mundo': ")
print(procesar_texto(texto, "eliminar", "mundo"))


# 38. Genera un programa que nos diga si es de noche, de día o tarde según la hora proporcionada por el usuario.
def determinar_momento_dia():
    hora = int(input("Introduce la hora (0-23): "))
    if 0 <= hora <= 5:
        return f"Es de madrugada/noche - '{hora}'"
    elif 6 <= hora <= 11:
        return f"Es de dia(mañana) - '{hora}'"
    elif 12 <= hora <= 17:
        return f"Es de tarde - '{hora}'"
    elif 18 <= hora <= 23:
        return f"Es de noche - '{hora}'"
    else:
        return f"Hora invalida - '{hora}'"
print(determinar_momento_dia())


# 39. Escribe un programa que determine qué calificación en texto tiene un alumno en base a su calificación numérica.
# Las reglas de calificación son:
# - 0 - 69 insuficiente
# - 70 - 79 bien
# - 80 - 89 muy bien
# - 90 - 100 excelente
# 39. Escribe un programa que determine qué calificación en texto tiene un alumno en base a su calificación numérica.
# Las reglas de calificación son:
# - 0 - 69 insuficiente
# - 70 - 79 bien
# - 80 - 89 muy bien
# - 90 - 100 excelente
def calificacion_en_texto():
    nota = int(input("Introduce la califacion para el alumno (0-100): "))
    if 0 <= nota <= 69:
        return f"La calificacion de la nota '{nota}' es 'insuficiente'"
    if 70 <= nota <= 79:
        return f"La calificacion de la nota '{nota}' es 'bien'"
    if 80 <= nota <= 89:
        return f"La calificacion de la nota '{nota}' es 'muy bien'"
    if 90 <= nota <= 100:
        return f"La calificacion de la nota '{nota}' es 'excelente'"
    else:
        return f"La nota '{nota}' es invalida"
    
print(calificacion_en_texto())


# 40. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo" , "circulo" o
# "triangulo" ) y datos (una tupla con los datos necesarios para calcular el área de la figura).
import math
def calcular_areas(figura, datos):
    if figura == "rectangulo":
        base, altura = datos
        area = base * altura
    elif figura == "circulo":
        radio = datos[0]
        area = math.pi * radio ** 2 
    elif figura == "triangulo":
        base, altura = datos
        area =  (base * altura) / 2
    else:
        return f"La figura '{figura}' no es valida"
    return round(area, 2)

area_rectangulo = calcular_areas("rectangulo", (2,3)) 
print(f"Area para rectangulo: {area_rectangulo}")
area_circulo = calcular_areas("circulo", (5,))
print(f"Area para circulo {area_circulo}")
area_triangulo = calcular_areas("triangulo", (2, 3))
print(f"Area para triangulo {area_triangulo}")


# 41. En este ejercicio, se te pedirá que escribas un programa en Python que utilice condicionales para determinar el
# monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe hacer lo
# siguiente:
# 1. Solicita al usuario que ingrese el precio original de un artículo.
# 2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
# 3. Si el usuario responde que sí, solicita que ingrese el valor del cupón de descuento.
# 4. Aplica el descuento al precio original del artículo, siempre y cuando el valor del cupón sea válido (es decir, mayor
# a cero). Por ejemplo, descuento de 15€.
# 5. Muestra el precio final de la compra, teniendo en cuenta el descuento aplicado o sin él.
# 6. Recuerda utilizar estructuras de control de flujo como if, elif y else para llevar a cabo estas acciones en tu
# programa de Python.
# 41.
def calcular_precio_final():
    try:
        precio_original = float(input("Ingresa el precio original del articulo: "))
        if precio_original < 0:
            print("El precio no puede ser negativo")
            return
        tiene_descuento = input("¿Tiene cupon de descuento (si/no): ").strip().lower()
        if tiene_descuento == "si" or tiene_descuento == "sí":
            valor_cupon_descuento = float(input("Ingresa el valor del cupon de descuento: "))
            if valor_cupon_descuento > 0:
                precio_final = precio_original - valor_cupon_descuento
                if precio_final < 0:
                    precio_final = 0
                print(f"El precio final despues del descuento es: {round(precio_final, 2)} euros")
            else: 
                print("El valor del cupon debe ser mayor que cero. No se aplico descuento.")
                print(f"El precio final es: {round(precio_original, 2)}")
        elif tiene_descuento == "no":
            print(f"El precio final es: {round(precio_original, 2)} euros")
        else: 
            print("Respuesta invalida. Debe de responder si o no")
    except ValueError:
        print("Por favor. Ingresa un numero")
        
calcular_precio_final()