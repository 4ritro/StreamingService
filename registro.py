"""
José Alejandro Hurtado Rodríguez
A01255215
Entradas: que me vez
Salidas: hola
"""
def registrar_pedido(fecha, catalogo, movimientos):
    if fecha == -1:
        print("La fecha no es válida")
        return
    usuario = input("Ingresa el usuario: ")
    clave = input("Ingresa la clave: ")
    if clave not in catalogo:
        print("La clave del producto no se encuentra en el catálogo")
        return
    minutos = int(input("Cuantos minutos la haz visto????"))
    dias = int(input("Ingresa los días que se va a rentar: "))
    with open("movimientos.txt", "a", encoding = "utf-8") as f:
        f.write(fecha + "," + usuario + "," + clave + "," + str(minutos) + "," + str(dias) + "\n")
    movimientos.append((fecha, usuario, clave, minutos, dias))
    print(movimientos)
def fecha_valida():
    fecha = input("Ingresa la fecha: ")
    fecha_lista = fecha.split("-")
    nueva_fecha = fecha_lista[0] + fecha_lista[1] + fecha_lista[2]
    if nueva_fecha.isdigit():
        return fecha
    else:
        return -1
def historial_cliente():
    busqueda = input("Ingresa una persona o clave: ")
    with open("movimientos.txt", encoding = "utf-8") as f:
        for linea in f:
            fecha, usuario, clave, minutos, dias = linea.strip().split(",")
            if clave == busqueda:
                print(f"{fecha} {clave} {dias} días y {minutos} vistos")
            elif usuario == busqueda:
                print(f"{fecha} {clave} {dias} días y {minutos} vistos")
def ingresos_por_categoria(catalogo):
    resumen = {}
    with open("movimientos.txt", encoding = "utf-8") as f:
        for linea in f:
            fecha, usuario, clave, minutos, dias = linea.strip().split(",")
            for nombre, datos in catalogo.items():
                if nombre == clave and datos[1] not in resumen:
                    resumen[datos[1]] = int(minutos)
                elif nombre == clave:
                    resumen[datos[1]] += int(minutos)
    return resumen
def unidades_por_producto():
    resumen = {}
    with open("movimientos.txt", encoding = "utf-8") as f:
        for linea in f:
            fecha, usuario, clave, minutos, dias = linea.strip().split(",")
            if clave not in resumen:
                resumen[clave] = int(dias)
            elif clave in resumen:
                resumen[clave] += int(dias)
    return resumen
def clave_mayor(resumen):
    mayor = 0
    for nombre, datos in resumen.items():
        if datos > mayor:
            mayor = datos
            mayor_nombre = nombre
    return (mayor_nombre, mayor)
movimientos = []
catalogo = {"P-001": ("Shrek", "Comedia", "67", "2067", "670")}
while True:
    print("1. registrar")
    print("2. historial")
    print("3. salir")
    print("4. minutos por genero")
    print("5. pelicula mas rentada")
    opcion = int(input("que eliges?: "))
    if opcion == 1:
        registrar_pedido(fecha_valida(), catalogo, movimientos)
    elif opcion == 2:
        historial_cliente()
    elif opcion == 3:
        break
    elif opcion == 4:
        resumen = ingresos_por_categoria(catalogo)
        print(resumen)
        mayor = 0
        for nombre, datos in resumen.items():
            if datos > mayor:
                mayor = datos
                mayor_nombre = nombre
        print(mayor_nombre)
    elif opcion == 5:
        print(f"{clave_mayor(unidades_por_producto())[0]} con {clave_mayor(unidades_por_producto())[1]} dias")
            
