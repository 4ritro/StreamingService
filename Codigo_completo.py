"""
TC1038 Fundamentos de Programación - Situación Problema
Sistema de información con archivos

Tema del Equipo: Servicio de Streaming Digital por renta
Integrantes y parte a cargo:
José Hurtado - A01255215 - Parte 1 y 5 - registrar_pedido() fecha_valida() historial_cliente() ingresos_por_categoria() unidades_por_producto() clave_mayor()
Arturo Valenzuela - A01255217 - Parte 3 y 4 - cargar_catalogo() cargar_movimientos() mostrar_catalogo() alerta() cliente_ranking() pelicula_ranking()
                                              mayor_dinero() mayor_actividad() generar_reporte()
Pablo Zazueta - A01255184 - Parte 2 - pedir_texto() pedir_int() pedir_float() validar_clave() validar_año() validar_duracion() 
                                      validar_precio() agregar_registro() modificar_registro() eliminar_registro(), checar_catalogo_vacio()
ARCHIVOS
  movimientos.txt  fecha,cliente,clave,minutos vistos,días de renta
  catalogo.txt     clave título género minutos año precio
  reporte.txt      cliente mas rentan, cliente más gastadero, genero más visto, minutos vistos/genero, película más rentada, película más taquillera

ESTRUCTURAS
  catalogo = {clave: (título, género, minutos, año, precio)}
  movimientos = [fecha, fecha, cliente, clave, minutos vistos, días de renta]
PREGUNTAS DE NEGOCIO
1. ¿Quién es el cliente más activo? 
2. ¿Quién es el cliente que más gasta?
3. ¿Cuál es el género más visto?
4. ¿Cual es la pelicula que más dinero genera?
"""
""" Declaraciones iniciales """
# archivos
archivom = "movimientos.txt"
archivoc = "catalogo.txt"
ARCHIVO_REPORTE = "reporte.txt"
# esctructuras
catalogo = {}
movimientos = []
""" Funciones auxiliares """
def checar_catalogo_vacio():
    if len(catalogo) <= 0:
        print("Catalogo vacio")
        return False
    return True
def pedir_texto(msg="texto aqui"):
    # pide y valida un texto sin comas
    texto = input(msg)
    if len(texto) <= 0 or "," in texto: 
        print("Texto sin comas")
        texto = pedir_texto(msg)
    return texto.strip()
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
    if clave.startswith("T-") and clave[-3::].isdigit() and len(clave) == 5:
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
""" Funciones Principales """
""" Arturo VC """
def cargar_catalogo(catalogo):
    with open(archivoc, encoding = "utf-8") as f:
        errores = 0
        cargas = 0
        for linea in f:
            try:
                clave, titulo, genero, minutos, anio, precio = linea.strip().split(",")
                catalogo[clave] = (titulo, genero, int(minutos), int(anio), float(precio))
                cargas += 1
            except ValueError as e:
                errores += 1
        print(f"Se cargaron {cargas} peliculas ({errores} lineas con error)")
def cargar_movimientos(movimientos):
    with open(archivom, encoding = "utf-8") as f:
        errores = 0
        cargas = 0
        for linea in f:
            try:
                fecha, usuario, clave, min_vistos, dias_renta = linea.strip().split(",")
                if clave not in catalogo:
                    raise ValueError
                else:
                    movimientos.append((fecha, usuario, clave, int(min_vistos), int(dias_renta)))
                    cargas += 1
            except ValueError as e:
                errores += 1
        print(f"Se cargaron {cargas} rentas ({errores} lineas con error)")
def mostrar_catalogo(catalogo): # opción 1
    contador = 0
    for clave,datos in catalogo.items():
        contador += 1
        titulo, genero, minutos, anio, precio = datos
        print(f"{contador}.- {clave} {titulo}, {genero}, {minutos} minutos, lanzamiento: {anio}, ${precio}")
def alerta(catalogo): # opción 10
    n_lista = []
    for clave, datos in catalogo.items():
        titulo, genero, minutos, anio, precio = datos
        if anio <= 2010: #La coondicion de alerta se puede cambiar
            n_lista.append(clave)
    return n_lista
def cliente_ranking(movimientos, catalogo):
    #total por persona
    gastos_cliente = {}
    
    for i in movimientos:
        fecha, usuario, pelicula, m_vistos, dias_renta = i

        if usuario not in gastos_cliente:
            gastos_cliente[usuario] = 0

        titulo, genero, duracion, anio, precio = catalogo[pelicula]
        gastos_cliente[usuario] += precio * dias_renta
            
    for usuario in gastos_cliente:
        gastos_cliente[usuario] = round(gastos_cliente[usuario], 2)
        
    lugares = {}
    for usuario in gastos_cliente:
        lugares[usuario] = 1
        for cliente,spending in gastos_cliente.items():
            if spending > gastos_cliente[usuario]:
                lugares[usuario] += 1
    return lugares, gastos_cliente

def pelicula_ranking(movimientos, catalogo):
    #total por persona
    gastos_pelicula = {}
    for clave,datos in catalogo.items():
        titulo, genero, duracion, anio, precio = datos
        gastos_pelicula[clave] = 0
        for movimiento in movimientos:
            fecha, usuario, pelicula, m_vistos, dias_renta = movimiento
            if clave == pelicula:
                gastos_pelicula[clave] += precio*dias_renta
                
    for clave in gastos_pelicula:
        gastos_pelicula[clave] = round(gastos_pelicula[clave], 2)
    lugares = {}
    for peliculas in gastos_pelicula:
        lugares[peliculas] = 1
        for spending in gastos_pelicula.values():
            if spending > gastos_pelicula[peliculas]:
                lugares[peliculas] += 1
    return lugares, gastos_pelicula
    
def mayor_dinero(lugares, gastos):
    claves = {}
    for persona,rank in lugares.items():
        if rank == 1:
            for cliente in gastos:
                if cliente == persona:
                    claves[persona] = gastos[cliente]
    return claves
def mayor_actividad(movimientos):
    rentas = {}
    for i in movimientos:
        fecha, usuario, clave, min_vistos, dias = i 
        if usuario not in rentas:
            rentas[usuario] = 1
        else:
            rentas[usuario] += 1
    mayor = ""
    mejores_clientes = []
    for j in rentas:
        if rentas[j] > rentas.get(mayor,0):
            mayor = j
    for d in rentas:
        if rentas[d] == rentas[mayor]:
            mejores_clientes.append(d)
    return mejores_clientes
def generar_reporte(catalogo, movimientos, clave_mayor, pelicula_mas):
    with open(ARCHIVO_REPORTE, "w", encoding = "utf-8") as f:
        f.write(f"Numero de registros: {len(catalogo)}\n")
        f.write(f"Numero de movimientos: {len(movimientos)}\n")
        mejores = mayor_actividad(movimientos)
        f.write(f"Los clientes más activos son:\n")
        for i in mejores:
            f.write(f"{i}\n")
        f.write("Cliente que más gasta:\n")
        c,d = cliente_ranking(movimientos, catalogo)
        c_mayor_gasto = mayor_dinero(c,d)
        for usuario, gasto in c_mayor_gasto.items():
            f.write(f"{usuario}: ${gasto:.2f}\n")                  
        f.write("Pelicula que más genera:\n")
        a,b = pelicula_ranking(movimientos, catalogo)
        p_mayor_gasto = mayor_dinero(a,b)
        for usuario, gasto in p_mayor_gasto.items():
            f.write(f"{usuario}: ${gasto:.2f}\n")
        f.write("Género más visto\n")
        f.write(f"{str(clave_mayor[0])}: {str(clave_mayor[1])}\n")
        f.write("Película más rentada(Titulo: Veces rentada)\n")
        f.write(f"{str(pelicula_mas[0])}: {str(pelicula_mas[1])}\n")
""" Pablo Kick """
def buscar_por_texto(): # opción 2
    # devuelve las claves con coincidencias entre el texto ingresado y los títulos
    resultados = []
    texto = pedir_texto("Buscar: ")
    for clave, campos in catalogo.items():
        if texto.lower() in campos[0].lower():
            resultados.append(clave)
            print(campos)
    if len(resultados) > 0:
        return resultados
    else:
        return "Sin coincidencias"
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
    with open(archivoc, "a", encoding="utf-8") as f:
        f.write(f"{clave},{titulo},{genero},{str(duracion)},{str(año)},{str(precio)}\n")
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
        # clave, titulo, genero, duracion, año, precio
        lineas = []
        with open(archivoc, "r", encoding="utf-8") as f:
            for linea in f:
                lineas.append(linea)
        with open(archivoc, "w", encoding="utf-8") as f:
            for linea in lineas:
                if linea.startswith(clave):
                    f.write(f"{clave},{lista_campos[0]},{lista_campos[1]},{str(lista_campos[2])},{str(lista_campos[3])},{str(lista_campos[4])}\n")
                else:
                    f.write(linea)
    except UnboundLocalError:
        # si el usuario decide no hacer un cambio, habrá un error porque "cosa" no tiene valor
        # este try hace que se ingore el cambio, pues de todas formas no hubo cambio
        pass
def eliminar_registro(): # opción 5
    # pide confirmación para eliminar un registro según su clave
    while True:
        clave = input("Producto a eliminar (clave): ")
        if validar_clave(clave, True):
            print(f"Producto {clave}: {catalogo[clave][0::]}")
            break
        else:
            print("Clave no existe")
    seguro = input("Confirmar eliminación (s/n): ").strip().lower()
    if seguro == "s":
        # si confirman, tiene que checar que no haya movimientos con esa clave
        with open(archivom, encoding="utf-8") as f:
            lectura = f.read()
            if clave in lectura:
                print("No se puede eliminar ese registro")
            else:
                # lo borra del diccionario
                del catalogo[clave]
                # reescribe el archivo catalogo.txt sin la película eliminada
                lineas = []
                with open(archivoc, "r", encoding="utf-8") as f:
                    for linea in f:
                        lineas.append(linea)
                with open(archivoc, "w", encoding="utf-8") as f:
                    for linea in lineas:
                        if linea.startswith(clave):
                            continue
                        f.write(linea)
                print("Eliminación completada")
    elif seguro == "n":
        print("Eliminación cancelada")
    else:
        # para evitar confusiones, si ingresas cualquier cosa, no te deja eliminarlo
        print("Ingresa 's' o 'n'")
""" José Hurtado """
def registrar_pedido(fecha, catalogo, movimientos):
    if fecha == -1:
        print("La fecha no es válida")
        return
    usuario = input("Ingresa el usuario: ")
    clave = input("Ingresa la clave: ")
    if clave not in catalogo:
        print("La clave del producto no se encuentra en el catálogo")
        return
    minutos = pedir_int(msg_input = "Ingresa los minutos que lo haz visto: ")
    dias = pedir_int(msg_input = "Ingresa los días que se va a rentar: ")
    with open("movimientos.txt", "a", encoding = "utf-8") as f:
        f.write(fecha + "," + usuario + "," + clave + "," + str(minutos) + "," + str(dias) + "\n")
    movimientos.append((fecha, usuario, clave, minutos, dias))
    print(movimientos)
def fecha_valida():
    fecha = input("Ingresa la fecha: ")
    if len(fecha) < 10 or "-" != fecha[4] or "-" != fecha[7]:
        return -1
    fecha_lista = fecha.split("-")
    try:
        if not validar_año(int(fecha_lista[0])) or int(fecha_lista[1]) > 12 or int(fecha_lista[1]) < 1 or int(fecha_lista[2]) > 31 or int(fecha_lista[2]) < 1:
            return -1
        elif (fecha_lista[1] == "04" or fecha_lista[1] == "06" or fecha_lista[1] == "09" or fecha_lista[1] == "11") and int(fecha_lista[2]) > 30:
            return -1
        elif int(fecha_lista[2]) > 29 and fecha_lista[1] == "02" and (int(fecha_lista[0]) % 400 == 0 or (int(fecha_lista[0]) % 4 == 0 and int(fecha_lista[0]) % 100 != 0)):
            return -1
        elif int(fecha_lista[2]) > 28 and fecha_lista[1] == "02":
            return -1
    except ValueError:
        return -1
    nueva_fecha = fecha_lista[0] + fecha_lista[1] + fecha_lista[2]
    if nueva_fecha.isdigit() and len(nueva_fecha) == 8 and len(fecha_lista[0]) == 4 and len(fecha_lista[1]) == 2:
        return fecha
    else:
        return -1
def historial_cliente(catalogo, movimientos):
    busqueda = input("Ingresa una persona o clave: ")
    for i in movimientos:
        for nombre, datos in catalogo.items():
            if i[2] == busqueda and nombre == i[2]:
                print(f"{i[0]} {datos[0]}, rentado {i[4]} días y {i[3]} minutos vistos")
            elif i[1] == busqueda and nombre == i[2]:
                print(f"{i[0]} {datos[0]}, rentado {i[4]} días y {i[3]} minutos vistos")
def ingresos_por_categoria(catalogo, movimientos):
    resumen = {}
    for i in movimientos:
        for nombre, datos in catalogo.items():
            if nombre == i[2] and datos[1] not in resumen:
                resumen[datos[1]] = int(i[3])
            elif nombre == i[2]:
                resumen[datos[1]] += int(i[3])
    for nombre, datos in resumen.items():
        print(f"{nombre}: {datos}")
    return resumen
def genero_mas_visto(catalogo, movimientos):
    resumen = {}
    for i in movimientos:
        for nombre, datos in catalogo.items():
            if nombre == i[2] and datos[1] not in resumen:
                resumen[datos[1]] = int(i[3])
            elif nombre == i[2]:
                resumen[datos[1]] += int(i[3])
    return resumen
def unidades_por_producto(catalogo, movimientos):
    resumen = {}
    for i in movimientos:
        for nombre, datos in catalogo.items():
            if i[2] == nombre and datos[0] not in resumen:
                resumen[datos[0]] = 1
            elif i[2] == nombre and datos[0] in resumen:
                resumen[datos[0]] += 1
    return resumen
def clave_mayor(resumen):
    mayor = 0
    for nombre, datos in resumen.items():
        if datos > mayor:
            mayor = datos
            mayor_nombre = nombre
    return (mayor_nombre, mayor)
""" Función Principal Principal """
def main():
    cargar_catalogo(catalogo)
    cargar_movimientos(movimientos)
    while True:
        print("------------------------")
        print("""0) Salir\n1) Mostrar catálogo\n2) Buscar por texto\n3) Agregar película\n4) Modificar película
5) Eliminar película\n6) Registrar pedido\n7) Historial\n8) Resumen por categoría\n9) Película más vista\n10) Alertas\n11) Ranking\n12) Reporte""")
        op = pedir_int("-> ", "Pon el número de la opción que quieras realizar")
        match op:
            case 1: # mostrar catálogo
                if checar_catalogo_vacio():
                    mostrar_catalogo(catalogo)
            case 2: # buscar por texto
                if checar_catalogo_vacio():
                    print(buscar_por_texto())
            case 3: # agregar registro
                agregar_registro()
            case 4: # modificar registro
                if checar_catalogo_vacio():
                    modificar_registro()
            case 5: # eliminar registro
                if checar_catalogo_vacio():
                    eliminar_registro()
            case 6: # registrar movimiento
                if checar_catalogo_vacio():
                    registrar_pedido(fecha_valida(), catalogo, movimientos)
            case 7: # historial
                if checar_catalogo_vacio():
                    historial_cliente(catalogo, movimientos)
            case 8: # minutos vistos por genero y genero más visto 
                if checar_catalogo_vacio():
                    print(clave_mayor(ingresos_por_categoria(catalogo, movimientos))[0])
            case 9: # pelicula más rentada
                if checar_catalogo_vacio():
                    print(f"{clave_mayor(unidades_por_producto(catalogo, movimientos))[0]}, {clave_mayor(unidades_por_producto(catalogo, movimientos))[1]} veces siendo rentada")
            case 10: # Peliculas ante 2010
                if checar_catalogo_vacio():
                    cumplen = alerta(catalogo)
                    for i in cumplen:
                        print(f"{i}")
                    print("Estas peliculas son antiguas, se recomienda reemplazarlas si sus rentas estan bajas")
            case 11: # rankea clientes y peliculas segun dinero generado 
                if checar_catalogo_vacio():
                    rank, gastos = pelicula_ranking(movimientos, catalogo)
                    print("Peliculas que más generan: ")
                    for peli,puesto in rank.items():
                        print(f"{peli} - lugar {puesto} (${gastos[peli]})")
                    print()
                    print("Clientes que más generan: ")    
                    rank2, gastos2 = cliente_ranking(movimientos, catalogo)
                    for cliente,puesto2 in rank2.items():
                        print(f"{cliente} - lugar {puesto2} (${gastos2[cliente]})")
            case 12: # reporte
                if checar_catalogo_vacio():
                    generar_reporte(catalogo, movimientos, clave_mayor(genero_mas_visto(catalogo, movimientos)), clave_mayor(unidades_por_producto(catalogo, movimientos)))
                    print("guardado exitosamente")
            case 0: # salir y guardar
                print("Saliste")
                return
            case _:
                print("Esa opción no existe")
main()