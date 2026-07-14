def leer_opcion():
    """Lee y valida la opcion del menu ingresada por el usuario."""
    while True:
        try:
            opcion = int(input("ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")
        
def buscar_codigo(codigo, productos):
    """Verifica la existencia del codigo en el diccionario de productos."""
    return codigo.upper() in productos
    
def unidades_categoria(categoria, productos, stock):
    """Verifica la existencia del codigo en el diccionario de productos. """
    # La validacion no distingu mayusculas y minusculas
    return codigo.upper() in productos
    
def unidades_categoria(categoria, productos, stock):
    """Calcula y muestra el total de unidades para una categoria especifica. """
    total_unidades = 0
    categoria_buscar = categoria.lower()   
    
    for cod, datos_stock in stock.items():
        if datos[1]. lower() == categoria_buscar:
            total_unidades += stock[cod][1]
            
        if p_min <= precio <= p_max and unidades != 0:
            nombre = productos[cod][0]
            resultados.append(f"'{nombre}--{cod}'")
            
    if not resultados: 
        print("\nNo hay productos en ese rango de precios.\n")
    else:
        resultados.sort()
        # formateando la salida para que coincida con el ejemplo
        cadena_resultados = ", ".join(resultados)
        print(f"\nLos productos encontrados son: [{cadena_resultados}]\n")
        
def actualizar_precio(codigo, nuevo_precio, productos, stock):
    """Actualiza el precio de un producto en el stock si el codigo existe."""
    codigo_upper = codigo.upper()
    if buscar_codigo(codigo_upper, productos):
        stock[codigo_upper][0] = int(nuevo_precio)
        return True
    return False

def elminar_producto(codigo, productos, stock):
    """Elimina un registro en ambos diccionarios si el codigo existe."""
    codigo_upper = codigo.upper()
    if buscar_codigo(codigo_upper, productos):
        del productos[codigo_upper]
        del stock[codigo_upper]
        return True
    return False 
# ==========================================
# FUNCIONES DE VALIDACIÓN PARA LA OPCIÓN 4
# ==========================================
def validar_codigo(codigo, productos):
    return codigo.strip() != "" and not buscar_codigo(codigo, productos)

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_categoria(categoria):
    return categoria.strip() != ""

def validar_marca(marca):
    return marca.strip() != ""

def validar_peso(peso_kg):
    try:
        return float(peso_kg) > 0
    except ValueError:
        return False

def validar_es_importado(es_importado):
    return es_importado.lower() in ['s', 'n']

def validar_es_para_cachorro(es_para_cachorro):
    return es_para_cachorro.lower() in ['s', 'n']

def validar_precio(precio):
    try:
        return int(precio) > 0
    except ValueError:
        return False

def validar_unidades(unidades):
    try:
        return int(unidades) >= 0
    except ValueError:
        return False

def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades, productos, stock):
    """Agrega un nuevo producto a los diccionarios."""
    cod_upper = codigo.upper()
    if buscar_codigo(cod_upper, productos):
        return False

    imp = True if es_importado.lower() == 's' else False
    cach = True if es_para_cachorro.lower() == 's' else False

    productos[cod_upper] = [nombre, categoria, marca, float(peso_kg), imp, cach]
    stock[cod_upper] = [int(precio), int(unidades)] 
    return True

# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================
    def main():
        #creacion de los diccionarios en el ambito del programa principal
        productos = {
'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
}

    stock = {
'M001': [32990, 12],
'M002': [9990, 0],
'M003': [5490, 25],
'M004': [7990, 5],
'M005': [11990, 7],
'M006': [24990, 3]
}

while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("====================================\n")

    opcion = leer_opcion()

    if opcion == 1:
        print()
        categoria = input("ingrese categoria a consultar: ")
        unidades_categoria(categoria, productos, stock)
    
    elif opcion == 2:
        print()
        while True:
            try:
                p_min = int(input("ingrese precio minimo: "))
                p_max = int(input("ingrese precio maximo: "))
                if p_mim >= 0 and p_max >= 0 and p_min <= _max:
                    break
                else:
                    print("Error: los valores deben ser mayores o iguales a cero y el minimo menor o igual al maximo. ")
            except ValueError:
                Print("\nDebe  ingresar valores entero\n")
            
        busqueda_precio(p_min, p_max, productos, stock)

    elif opcion == 3:
        print()
        while True:
            codigo = input("Ingrese codigo del producto: ")
            while True:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        break
                    else:
                        print("El precio debe ser un número entero positivo.")
                except ValueError:
                    print("Debe ingresar un valor entero.")

        if actualizar_precio(codigo, nuevo_precio, productos, stock):
            print("\nPrecio actualizado\n")
        else:
            print("\nEl código no existe\n")

        respuesta = input("¿Desea actualizar otro precio (s/n)?: ").lower()
        if respuesta != 's':
            break

    elif opcion == 4:
        print()
        cod = input("Ingrese código del producto: ")
        nom = input("Ingrese nombre: ")
        cat = input("Ingrese categoría: ")
        ar = input("Ingrese marca: ")
        pes = input("Ingrese peso (kg): ")
        imp = input("¿Es importado? (s/n): ")
        cac = input("¿Es para cachorro? (s/n): ")
        pre = input("Ingrese precio: ")
        uni = input("Ingrese unidades: ")

        # Verificación en bloque según las instrucciones
        if not validar_codigo(cod, productos):
            print("\nError: Código inválido o ya existe.\n")
    elif not validar_nombre(nom):
        print("\nError: Nombre inválido.\n")
    elif not validar_categoria(cat):
        print("\nError: Categoría inválida.\n")
    elif not validar_marca(mar):
        print("\nError: Marca inválida.\n")
    elif not validar_peso(pes):
        print("\nError: Peso inválido.\n")
    elif not validar_es_importado(imp):
        print("\nError: Valor de importado inválido.\n")
    elif not validar_es_para_cachorro(cac):
        print("\nError: Valor para cachorro inválido.\n")
    elif not validar_precio(pre):
        print("\nError: Precio inválido.\n")
    elif not validar_unidades(uni):
        print("\nError: Unidades inválidas.\n")
        
    else:
        if agregar_producto(cod, nom, cat, mar, pes, imp, cac, pre, uni, productos, stock):
            print("\nProducto agregado\n")
        else:
            print("\nEl código ya existe\n")
    
    elif opcion == 5:
        print()
        codigo = input("Ingrese código del producto: ")
        if eliminar_producto(codigo, productos, stock):
            print("\nProducto eliminado\n")
        else:
            print("\nEl código no existe\n")

        elif opcion == 6:
            print("\nPrograma finalizado.")
            break
    
if __name__ == "__main__":
    main()