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

def ranking(movimientos, catalogo):
    #total por persona
    gastos_cliente = {}
    for i in movimientos:
        fecha, usuario, pelicula, m_vistos, dias_renta = i
        for clave,datos in catalogo.items():
            titulo, genero, duracion, anio, precio = datos
            if clave == pelicula:
                if usuario not in gastos_cliente:
                    gastos_cliente[usuario] = precio
                else:
                    gastos_cliente[usuario] += precio
    lugares = {}
    for usuario in gastos_cliente:
        lugares[usuario] = 1
        for cliente,spending in gastos_cliente.items():
            if spending > gastos_cliente[usuario]:
                lugares[usuario] += 1
    return lugares, gastos_cliente
                
def mayor_actividad(movimientos):
    rentas = {}
    for i in movimientos:
        i = fecha, usuario, clave, min_vistos, dias
        if usuario not in rentas:
            rentas[usuario] = 1
        else:
            rentas[usuario] += 1
    mayor = ""
    clientes
    for j in rentas:
        if rentas[j] > rentas.get(mayor,0):
            mayor = j
        
            

    
"""        
def generar_reporte():
    with open(ARCHIVO_REPORTE, "w", encoding = "utf-8") as f:
        
  """              
        
        
            
    
    
cargar_catalogo(catalogo)
print(catalogo)
cargar_movimientos(movimientos)
print(movimientos)
"""
mostrar_catalogo(catalogo)
print(alerta(catalogo))
  """
print(ranking(movimientos, catalogo))


"""   
def guardar_catalogo():
    
    
    
def por_resurtir():
    
def gasto_por_cliente():
    
def lugares():
    
def generar_reporte():
           """                        
