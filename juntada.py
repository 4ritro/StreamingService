# funciones auxiliares
def pedir_texto(msg="texto aqui"):
    # pide y valida un texto sin comas
    texto = input(msg)
    if len(texto) <= 0 or "," in texto: 
        print("Texto sin comas")
        texto = pedir_texto(msg)
    return texto
def pedir_int(msg_input="un int", msg_error="Error: no era un int"):
    # pide un número y valida que sea int
    try:
        n = int(input(msg_input))
    except ValueError:
        print(msg_error)
        n = pedir_int(msg_input, msg_error)
    return n
def pedir_float(msg_input="un float", msg_error="Error: no era un float"):
    # pide un número y valida que sea float
    try:
        n = float(input(msg_input))
    except ValueError:
        print(msg_error)
        n = pedir_float(msg_input, msg_error)
    return n
def validar_clave(clave, dentro = True):
    # checa el formato de las claves
    if clave.startswith("T-") and clave[-3::].isdigit():
        # este if es para validar si quieres una clave existente o nueva
        if dentro:
            # True para existente
            return clave in catalogo
        else:
            # False para nueva
            return clave not in catalogo
    else:
        return False
def validar_duracion(minutos):
    if minutos <= 0:
        print("Duración inválida")
        return False
    return True
def validar_año(año):
    if año < 1888 or año > 2026:
        print("Año inválido")
        return False
    return True
def validar_precio(precio):
    if precio <= 0:
        print("Precio inválido")
        return False
    return True
# funciones principales
def agregar_registro(): # opcion 3
    # pide los campos: clave, titulo, genero, duracion, año, precio
    # validando cada uno
    while True:
        clave = input("Clave: ")
        if validar_clave(clave, False):
            break
        else:
            print("Clave inválida o ya existe")
    titulo = pedir_texto("Título: ").strip().title()
    genero = pedir_texto("Género: ").strip().title()
    while True:
        duracion = pedir_int("Minutos: ", "Poner la duración en minutos")
        if validar_duracion(duracion):
            break
    while True:
        año = pedir_int("Año: ", "Año en que salió la película en números")
        if validar_año(año):
            break
    while True:
        precio = pedir_float("Precio: ", "Solo el precio de la película en números")
        if validar_precio(precio):
            break
    # guarda el nuevo registro en el catálogo
    catalogo[clave] = (titulo, genero, duracion, año, precio)
    with open("catalogo (2).txt", "a", encoding="utf-8") as f:
        f.write(clave, titulo, genero, str(duracion), str(año), str(precio), sep=",")
def modificar_registro(): # opción 4
    # cambia un campo en un registro ya existente
    while True:
        clave = input("Clave: ")
        if validar_clave(clave, True):
            break
        else:
            print("Clave inválida o no existe")
    # enseña los campos actuales
    campos = catalogo[clave]
    print("Campos:", campos)
    # pregunta cuál cambiar y valida los datos
    while True:
        campo = pedir_int("Campo a cambiar (1-5) (-1 para salir): ", "Ingrese un número")
        match campo:
            case -1:
                # para salir
                print("Saliste de 'modificar registro'")
                break
            case 1:
                # cambiar título
                cosa = pedir_texto("Nuevo título: ").strip().title()
                break
            case 2:
                # cambiar género
                cosa = pedir_texto("Nuevo género: ").strip().title()
                break
            case 3:
                # cambiar duración
                cosa = pedir_int("Nueva duración: ", "Duración en número de minutos")
                if validar_duracion(cosa):
                    break
            case 4:
                # cambiar año
                cosa = pedir_int("Nuevo año: ", "Año en números")
                if validar_año(cosa):
                    break
            case 5:
                # cambiar precio
                cosa = pedir_float("Nuevo precio: ", "Solo el precio en números")
                if validar_precio(cosa):
                    break
            case _:
                print("Esa opción no existe")
    # actualiza el catálogo con el nuevo campo
    try:
        lista_campos = list(campos)
        lista_campos[campo-1] = cosa
        campos = tuple(lista_campos)
        catalogo[clave] = campos
        print(f"Producto {clave} actualizado:", campos)
    except UnboundLocalError:
        # si el usuario decide no hacer un cambio, habrá un error porque "cosa" no tiene valor
        # este try hace que se ingore el cambio, pues de todas formas no hubo cambio
        pass
def eliminar_registro(): # opción 5
    # pide confirmación para eliminar un registro según su clave
    while True:
        clave = input("Producto a eliminar (clave): ")
        if validar_clave(clave, True):
            print(f"Producto {clave}: {catalogo[clave][1::]}")
            break
        else:
            print("Clave no existe")
    seguro = input("Confirmar eliminación (s/n): ").strip().lower()
    if seguro == "s":
        # si confirman, tiene que checar que no haya movimientos con esa clave
        with open("movimientos (1).txt", encoding="utf-8") as f:
            lectura = f.read()
            if clave in lectura:
                print("No se puede eliminar ese registro")
            else:
                del catalogo[clave]
                print("Eliminación completada")
    elif seguro == "n":
        print("Eliminación cancelada")
    else:
        # para evitar confusiones, si ingresas cualquier cosa, no te deja eliminarlo
        print("Ingresa 's' o 'n'")
def main():
    op = input()
    match op:
        case 1: # mostrar catálogo
            pass
        case 2: # buscar por texto
            pass
        case 3: # agregar registro
            agregar_registro()
        case 4: # modificar registro
            modificar_registro()
        case 5: # eliminar registro
            eliminar_registro()
        case 6: # registrar movimiento
            pass
        case 7: # historial
            pass
        case 8: # resumen por categoría 
            pass
        case 9: # elemento mayor valor
            pass
        case 10: # alerta
            pass
        case 11: # ranking
            pass
        case 12: # reporte
            pass
        case 0: # salir y guardar
            pass
        case _:
            print("Esa opción no existe")
main()
