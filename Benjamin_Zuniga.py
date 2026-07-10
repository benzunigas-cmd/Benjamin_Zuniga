def leer_opcion():
    try:
        opcion = int(input("Ingrese opción: "))
        if opcion == 1:
            return opcion
        elif opcion == 2:
            return opcion
        elif opcion == 3:
            return opcion
        elif opcion == 4:
            return opcion
        elif opcion == 5:
            return opcion
        elif opcion == 6:
            return opcion
        else:
            print("Debe seleccionar una opción válida")
            return -1
    except ValueError:
        print("Debe seleccionar una opción válida")
        return -1
def buscar_codigo(codigo, diccionario):
    if codigo.upper() in diccionario:
        return True
    else:
        return False
def validar_precio(precio):
    if precio > 0:
        return True
    else:
        return False

def validar_cupos(cupos):
    if cupos >= 0:
        return True
    else:
        return False

def cupos_tipo(tipo, planes, inscripciones):
    total = 0
    for cod, datos in planes.items():
        tipo_plan = datos[1]
        if tipo_plan.lower() == tipo.lower():
            cupos_disponibles = inscripciones[cod][1]
            total = total + cupos_disponibles
            
    print(f"El total de cupos disponibles es: {total}")

def busqueda_precio(p_min, p_max, planes, inscripciones):
    resultados = []
    for cod, datos_insc in inscripciones.items():
        precio = datos_insc[0]
        cupos = datos_insc[1]
        if precio >= p_min:
            if precio <= p_max:
                if cupos > 0:
                    nombre = planes[cod][0]
                    texto_resultado = nombre + "--" + cod
                    resultados.append(texto_resultado)
    if len(resultados) > 0:
        resultados.sort()
        print(f"Los planes encontrados son: {resultados}")
    else:
        print("No hay planes en ese rango de precios.")

def actualizar_precio(codigo, nuevo_precio, inscripciones):
    cod = codigo.upper()
    if buscar_codigo(cod, inscripciones) == True:
        inscripciones[cod][0] = nuevo_precio
        return True
    else:
        return False

def eliminar_plan(codigo, planes, inscripciones):
    cod = codigo.upper()
    if buscar_codigo(cod, planes) == True:
        del planes[cod]
        del inscripciones[cod]
        return True
    else:
        return False

def main():
    planes = {
        'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
        'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
        'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
        'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
        'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
        'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
    }
    
    inscripciones = {
        'F001': [14990, 30],
        'F002': [22990, 10],
        'F003': [39990, 0],
        'F004': [35990, 6],
        'F005': [159990, 2],
        'F006': [18990, 15],
    }

    while True:
        print("\nMENÚ PRINCIPAL")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        
        opcion = leer_opcion()
        if opcion == -1:
            continue
        
        if opcion == 1:
            tipo = input("Ingrese tipo de plan a consultar: ")
            cupos_tipo(tipo, planes, inscripciones)
            
        elif opcion == 2:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                
                if p_min >= 0:
                    if p_max >= p_min:
                        busqueda_precio(p_min, p_max, planes, inscripciones)
                    else:
                        print("Los precios deben ser positivos y el máximo mayor o igual al mínimo.")
                else:
                    print("Los precios deben ser positivos y el máximo mayor o igual al mínimo.")
            except ValueError:
                print("Debe ingresar valores enteros")
                
        elif opcion == 3:
            resp = 's'
            while resp.lower() == 's':
                codigo = input("Ingrese código del plan: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if validar_precio(nuevo_precio) == True:
                        if actualizar_precio(codigo, nuevo_precio, inscripciones) == True:
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("El precio debe ser mayor a cero.")
                except ValueError:
                    print("El precio debe ser un número entero.")
                    
                resp = input("¿Desea actualizar otro precio (s/n)?: ")
                
        elif opcion == 4:
            codigo = input("Ingrese código del plan: ").upper()
            
            if codigo == "":
                print("Error: El código es inválido.")
                continue
                
            if buscar_codigo(codigo, planes) == True:
                print("Error: El código ya existe.")
                continue
                
            nombre = input("Ingrese nombre del plan: ")
            tipo = input("Ingrese tipo (mensual/trimestral/anual): ").lower()
            
            es_tipo_valido = False
            if tipo == 'mensual':
                es_tipo_valido = True
            elif tipo == 'trimestral':
                es_tipo_valido = True
            elif tipo == 'anual':
                es_tipo_valido = True
                
            if es_tipo_valido == True:
                try:
                    duracion = int(input("Ingrese duración (meses): "))
                    acceso_piscina = input("¿Incluye acceso a piscina? (s/n): ")
                    incluye_clases = input("¿Incluye clases grupales? (s/n): ")
                    horario = input("Ingrese horario: ")
                    precio = int(input("Ingrese precio: "))
                    cupos = int(input("Ingrese cupos: "))
                    
                    if validar_precio(precio) == True:
                        if validar_cupos(cupos) == True:
                            if acceso_piscina == 's':
                                piscina_bool = True
                            else:
                                piscina_bool = False
                                
                            if incluye_clases == 's':
                                clases_bool = True
                            else:
                                clases_bool = False
                            
                            planes[codigo] = [nombre, tipo, duracion, piscina_bool, clases_bool, horario]
                            inscripciones[codigo] = [precio, cupos]
                            print("Plan agregado")
                        else:
                            print("Error: Los cupos deben ser mayor o igual a cero.")
                    else:
                        print("Error: El precio debe ser mayor a cero.")
                except ValueError:
                    print("Error: Debe ingresar números enteros en duración, precio y cupos.")
            else:
                print("Error en tipo.")
        elif opcion == 5:
            codigo = input("Ingrese código del plan a eliminar: ")
            if eliminar_plan(codigo, planes, inscripciones) == True:
                print("Plan eliminado")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")
            break
main()