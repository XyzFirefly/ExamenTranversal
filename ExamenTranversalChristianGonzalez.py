#Creamos los diccionarios que el ejercicio piden
libros = {
    'L001': ['Sombras del Sur', 'A. Rojas', 'novela', 2019, 'AndesPress', False],
    'L002': ['Python en Ruta', 'M. Diaz', 'tecnología', 2023, 'CodeBooks', True],
    'L003': ['Mar y Viento', 'C. Silva', "poesia", 2017, 'Litoral', False],
    'L004': ['Historia Breve', 'J. Pérez', 'historia', 2015, 'Cronos', False],
    'L005': ['Mundos Lejanos', 'L. Torres', 'ciencia ficción', 2021, 'Orión', True],
    'L006': ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False]
}

prestamos = {
    'L001': [500, 4],
    'L002': [700, 0],
    'L003': [300, 10],
    'L004': [400, 2],
    'L005': [600, 1],
    'L006': [350, 6]
}

#Cree una funcion para poder verificar los valores int que en el ejercicio no pedian que fuera separado
def check_int(texto):
    while True:
        try:
            do = int(input(texto))
            if do > 0:
                break
            else:
                raise ValueError
        except ValueError:
            print("Tiene que ser un numero entero mayor a 0!")
    return do
#Aqui lo mismo pero para las multas
def check_multa(texto, respuesta):
    while True:
        try:
            do = int(input(texto))
            if do >= 0:
                break
            else:
                raise ValueError
        except ValueError:
            print(respuesta)
    return do
#Se crea la funcion de leer la opcion, se confirma de una que si esta dentro del rango, y si no esta se devuelve un 0 para que no crashee
#El main por valor null
def leer_opcion():
    try:
        opc = int(input("Ingrese el numero de la opcion que quiere elegir: "))
        if opc >= 1 and opc <= 6:
            return opc
        else:
            raise ValueError
    except ValueError:
        print("Debe seleccionar una opción válida")
        return 0
#Se crea el menu para usarlo despues
def menu():
    print("""
========== MENÚ PRINCIPAL ==========
1. Copias por género
2. Búsqueda de libros por rango de multa
3. Actualizar multa de libro
4. Agregar libro
5. Eliminar libro
6. Salir""")
#se crea la funcion copias por genero
def copias_por_genero(libro, prestamo, genero):
    #Se crea una variable que guarde el genero en lower para no transformarlo en cada iteracion
    new_genero = genero.lower()
    #Se crea la variable para guardar las copias
    totalCopias = 0
    #Se usa el .items() para poder usar key y guardar las exactas copias de ese genero
    for key, value in libro.items():
        if value[2].lower() == new_genero:
            totalCopias += prestamo[key][1]
    #Se muestra la cantidad de copias al usuario, y si no encuentra nada se le informa
    if totalCopias != 0:
        print(f"El total de copias disponibles es: {totalCopias}")
    else:
        print("No hay copias disponibles de ese genero.")

def busqueda_multa(libro, prestamo, multa_min, multa_max):
    #Se inicia la lista de prestamos para guardar el texto
    lista_prestamos = []
    for key, value in prestamo.items():
        #Se verifica que la multa de cada libro sea entre los valores que el usuario pide, y que tenga mas de 0 stock
        if value[0] >= multa_min and value[0] <= multa_max and value[1] > 0:
            #Se crea una variable texto porque se me hace mas facil entenderlo asi y luego lo mandamos al final de la lista
            texto = f"{libro[key][0]}--{key}"
            lista_prestamos.append(texto)
    #Se crea la lista ordenada alfabeticamente
    lista_sorteada = sorted(lista_prestamos)
    #Se muestra los libros con su titulo y codigo o sino se le informa al usuario
    if len(lista_prestamos) != 0:
        print(f"Los libros encontrados son: {lista_sorteada}")
    else:
        print("No hay libros en ese rango de multa.")
#Se crea la funcion buscar codigo 
def buscar_codigo(prestamo, codigo):
    #Lo transformo la llave a mayusculas para mas facil comparar
    for key in prestamo.keys():
        if key.upper() == codigo:
            return True
    return False

def actualizar_multa(prestamo, codigo, nueva_multa):
    #Transformo el codigo a mayuscula para que sea igual que el de buscar codigo
    codigo_min = codigo.upper()
    existe = buscar_codigo(prestamo, codigo_min)
    #Se compara y se muestra lo correspondiente
    if existe == False:
        return existe
    else:
        #Se actualiza la multa del libro ya verificado que existe
        prestamo[codigo.upper()][0] = nueva_multa
        return True

#Se usa lo mismo de len() en cada string para verificar que no sea vacio o con solo espacios

def codigo_validacion(codigo):
    if len(codigo) == 0:
        return False
    else:
        return True

def titulo_validacion(titulo):
    if len(titulo) == 0:
        return False
    else:
        return True
def genero_validacion(genero):
    if len(genero) == 0:
        return False
    else:
        return True
def autor_validacion(autor):
    if len(autor) == 0:
        return False
    else:
        return True
#Se usa try para que si la transfromacion sale mal, se va a valueError, lo mismo con cada otra que usa try en estas verificaciones
def año_validacion(año):
    try:
        if int(año) > 0:
            return True
        else:
            raise ValueError
    except ValueError:
        return False

def editorial_validacion(editorial):
    if len(editorial) == 0:
        return False
    else:
        return True
    
def esNovedad_validacion(novedad):
    if len(novedad) == 1:
        if "s" in novedad or "n" in novedad:
            return True
    return False

def precioMulta_validacion(multa):
    try:
        if int(multa) > 0:
            return True
    except ValueError:
        return False

def copiasDisponibles_validacion(copias):
    try:
        if int(copias) >= 0:
            return True
    except ValueError:
        return False



def agregar_libro(libro, prestamo, codigo, titulo, autor, genero, año, editorial, es_novedad, precio_multa, copias_disponibles):
    #Se verifica que codigo no este en el diccionario para poder agregarlo
    if not codigo in libro or not codigo in prestamo:
        #Se transforma a True o False para poder guardarlo en la lista
        if es_novedad == "s":
            es_novedad = True
        else:
            es_novedad = False
        #Se actualizan los dos diccionarios con los nuevos valores
        libro.update(
            {codigo: [titulo, autor, genero, año, editorial, es_novedad]}

        )
        prestamo.update(
            {codigo: [precio_multa, copias_disponibles]}
        )
        return True
    else:
        return False
    
def eliminar_libro(libro, prestamo, codigo):
    #Se transformer a mayusculas ya que el buscar codigo usa mayusculas
    codigo_min = codigo.upper()
    ver = buscar_codigo(prestamo, codigo_min)
    #Se compara y luego se elimina del diccionario
    if ver == True:
        libro.pop(codigo_min)
        prestamo.pop(codigo_min)
        return True
    else:
        return False
while True:
    menu()
    elegir = leer_opcion()

    if elegir == 1:
        #Se pide al genero al usuario y luego se entrega
        genero = input("Ingrese genero a consultar: ")
        #En todas las funciones se sube libros o prestamos
        copias_por_genero(libros, prestamos, genero)
    elif elegir == 2:
        while True:
            #Se verifica que sean integers correctos
            min_precio = check_multa("Ingrese multa minima: ", "Debe ingresar valores enteros")
            max_precio = check_multa("Ingrese multa maxima: ", "Debe ingresar valores enteros")
            #Si el menor es mayor al max se devuelve
            if min_precio > max_precio:
                print("El precio menor no puede ser mayor al precio maximo!")
                continue
            else:
                break
        busqueda_multa(libros, prestamos, min_precio, max_precio)
    elif elegir == 3:
        while True:
            #Se usa strip para que incluso si el usuario usa muchos espacios se eliminan de los extremos
            codigo = input("Ingrese codigo del libro: ").strip()
            nueva_multa = check_int("Ingrese el precio de la nueva multa: ")
            checkear = actualizar_multa(prestamos, codigo, nueva_multa)
            #Se checkea
            if checkear == True:
                print("Multa actualizada")
            else:
                print("El codigo no existe")
            #Se pregunta si quiere volver a intentarlo
            continuar = (input("¿Desea actualizar otra multa (s/n)?").lower()).strip()

            if continuar == "s":
                pass
            else:
                break
    elif elegir == 4:
        #Esta asquerosidad pasa 9 veces y solamente verifica si vuelve True o False y si pasa todas va al final
        while True:
            codigo_1 = (input("Ingrese codigo del libro: ").upper()).strip()
            val_cod = codigo_validacion(codigo_1)
            if val_cod == True:
                break
            else:
                print("No puede ser solo espacios o vacio.")
        while True:
            titulo = (input("Ingrese titulo: ")).strip()
            val_tit = titulo_validacion(titulo)
            if val_tit == True:
                break
            else:
                print("No puede ser solo espacios o vacio.")
        while True:
            autor = (input("Ingrese autor: ")).strip()
            val_aut = autor_validacion(autor)
            if val_aut == True:
                break
            else:
                print("No puede ser solo espacios o vacio.")
        while True:
            genero = (input("Ingrese genero: ")).strip()
            val_gen = genero_validacion(genero)
            if val_gen == True:
                break
            else:
                print("No puede ser solo espacios o vacio.")
        while True:
            año = input("Ingrese año de publicación: ")
            val_año = año_validacion(año)
            if val_año == True:
                año = int(año)
                break
            else:
                print("Tiene que ser un numero entero mayor a 0!")
        while True:
            editorial = (input("Ingrese editorial: ")).strip()
            val_edi = editorial_validacion(editorial)
            if val_edi == True:
                break
            else:
                print("No puede ser solo espacios o vacio.")
        while True:
            novedad = (input("Es novedad? (s/n): ")).strip()
            val_nov = esNovedad_validacion(novedad)
            if val_nov == True:
                break
            else:
                print("Tiene que ser s o n.")
        while True:
            multa = input("Ingrese precio multa: ")
            val_mul = precioMulta_validacion(multa)
            if val_mul == True:
                multa = int(multa)
                break
            else:
                print("Tiene que ser un numero entero mayor a 0!")

        while True:
            copias = input("Ingrese copias disponibles: ")
            val_cop = copiasDisponibles_validacion(copias)
            if val_cop == True:
                copias = int(copias)
                break
            else:
                print("Tiene que ser un numero entero mayor o igual a 0!")
        #Se guarda en una varuable para confirmar si es True o false para la ultima verificacion
        checkear_libro = agregar_libro(libros, prestamos, codigo_1, titulo, autor, genero, año, editorial, novedad, multa, copias)
        if checkear_libro == True:
            print("Libro agregado")
        else:
            print("El código ya existe")
    elif elegir == 5:
        #Se pregunta por el codigo y luego se envia para ver si es True o False y se da el texto correspondiente
        codigo_eliminar = input("Ingrese el codigo que desea eliminar: ").strip()
        checkear_eliminado = eliminar_libro(libros, prestamos, codigo_eliminar)

        if checkear_eliminado == True:
            print("Libro eliminado")
        else:
            print("El codigo no existe")
    elif elegir == 6:
        print("Programa finalizado.")
        break

#No quise escribir mas, me dio flojera