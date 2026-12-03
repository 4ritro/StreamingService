archivom = "movimientos.txt"
archivoc = "catalogo.txt"
ARCHIVO_REPORTE = "reporte.txt"
catalogo = {}
movimientos = []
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

      
      
def mostrar_catalogo(catalogo):
    contador = 0
    for clave,datos in catalogo.items():
        contador += 1
        titulo, genero, minutos, anio, precio = datos
        print(f"{contador}.- {clave} {titulo}, {genero}, {minutos} minutos, lanzamiento: {anio}, ${precio}")
        
def alerta(catalogo):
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
        for clave,datos in catalogo.items():
            titulo, genero, duracion, anio, precio = datos
            if clave == pelicula:
                if usuario not in gastos_cliente:
                    gastos_cliente[usuario] = precio*dias_renta
                else:
                    gastos_cliente[usuario] += precio*dias_renta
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
        for i in movimientos:
            fecha, usuario, pelicula, m_vistos, dias_renta = i
            if clave == pelicula:
                if clave not in gastos_pelicula:
                    gastos_pelicula[clave] = round(precio*dias_renta,2)
                else:
                    gastos_pelicula[clave] += round(precio*dias_renta,2)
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

      
def generar_reporte(catalogo, movimientos):
    with open(ARCHIVO_REPORTE, "w", encoding = "utf-8") as f:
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
        
        
        
            
    
    
cargar_catalogo(catalogo)
#print(catalogo)
cargar_movimientos(movimientos)
#print(movimientoscuando)
#mostrar_catalogo(catalogo)

#print(alerta(catalogo))
x, y = cliente_ranking(movimientos, catalogo)

print(mayor_dinero(x,y))

generar_reporte(catalogo, movimientos)




