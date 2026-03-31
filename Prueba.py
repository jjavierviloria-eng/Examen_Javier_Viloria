import csv

def registrar_estudiante(inventario, id, nombre, edad, curso, estado):
    estudiante = {"id": int(id), "nombre": nombre, "edad": int(edad), "curso": curso, "estado": estado }
    inventario.append(id, nombre, edad, curso, estado)
    print(f"ID '{id}' agregado correctamente.")
    print(f"Nombre '{nombre}' agregado correctamente.")
    print(f"Edad '{edad}' agregado correctamente.")
    print(f"Curso '{curso}' agregado correctamente.")
    print(f"Estado '{estado}' agregado correctamente.")

def mostrar_inventario(inventario):
    print("\n" + "-" * 55)
    print("               INVENTARIO")
    print("-" * 55)
    if not inventario:
        print("El inventario esta vacío.")
    else:
        for p in inventario:
            print(f"ID: {p['ID']}"
                  f"Nombre: {p['nombre']}"
                  f"Edad: {p['edad']}" 
                  f"Curso: {p['curso']}"
                  f"Estado: {p['estado']}")
    print("-" * 55)

def buscar_estudiante(inventario, id, nombre, edad, curso, estado):
    
    for estudiante in inventario:
        if estudiante["ID"].lower() == id.lower():
            return estudiante
        else:
            if estudiante["nombre"].lower() == nombre.lower():
                return estudiante
    return None

def actualizar_estudiante(inventario, id, nombre, nuevo_edad=None, nuevo_curso=None, nuevo_estado=None):
    estudiante = buscar_estudiante(inventario, nombre, id)
    if estudiante is None:
        print(f"Estudiante '{id}' no encontrado.")
        return False
    if estudiante is None:
        print(f" '{nombre}' no encontrado.")
        return False
    
    if nuevo_edad is not None:
        estudiante["edad"] = float(nuevo_edad)
    if nuevo_curso is not None:
        estudiante["curso"] = float(nuevo_curso)
    if nuevo_estado is not None:
        estudiante["estado"] = float(nuevo_estado)
    
    print(f"La Edad de '{nombre}' fue actualizado correctamente.")
    print(f"El Curso de '{nombre}' fue actualizado correctamente.")
    print(f"El Estado de '{nombre}' fue actualizado correctamente.")
    return True

def eliminar_estudiante(inventario, nombre, id):
    estudiante = buscar_estudiante(inventario, nombre, id)
    if estudiante is None:
        print(f"Estudiante '{nombre}' no fue encontrado.")
        return False
    
    if estudiante is None:
        print(f"Estudiante con la id '{id}' no fue encontrado.")
        return False
    
    inventario.remove(estudiante)
    print(f"El estudiante '{nombre}' fue eliminado correctamente.")
    return True


def guardar_csv(inventario, ruta,incluir_header= True):
    if not inventario:
        print("El inventario esta vacio. Nohat nada que guardar.")
        return
    
    try:
        with open(ruta,"w", newline="", encoding="utf-8") as archivo:
            escritor= csv.writer(archivo)
            if incluir_header:
                escritor.writerow(["nombre", "id", "edad", "curso", "estado"])
            for estudiante in inventario:
                escritor.writerow([estudiante["nombre"],
                                   estudiante["id"],
                                   estudiante["edad"],
                                   estudiante["curso"],
                                   estudiante["estado"]])
        print(f"Inventario guardado en {ruta}")
    except PermissionError:
        print(f"Error: no se tiene permisos para escribir en '{ruta}'.")
    except OSError as e:
        print (f"Error al guardar el archivo: {e}")


def carga_csv(ruta):

    estudiantes = []
    filas_invalidas = 0

    try:
        with open(ruta, "r", newline="", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            encabezado = next(lector, None)

            if encabezado is None or [c.strip().lower() for c in encabezado] != ["nombre", "id", "edad", "curso", "estado"]:
                print("Error: el archivo no tiene encabezado valido (nombre,id,edad,curso,estado).")
                return estudiantes
            
            for fila in lector:
                if len(fila) != 3:
                    filas_invalidas += 1
                    continue
                nombre, id_str, edad_str, curso_str, estado = fila
                try:
                    id = int(id_str)
                    edad = int(edad_str)
                    curso = int(curso_str)
                    if id < 0 or edad < 0 or curso < 0:
                        filas_invalidas += 1
                        continue
                    estudiantes.append({"nombre": nombre.strip(),
                                       "id": id,
                                       "edad": edad,
                                       "curso": curso,
                                       "estado": estado.strip})
                except ValueError:
                    filas_invalidas += 1
                    continue
    
    except FileExistsError:
        print(f"Error: no se encontro el archivo '{ruta}'.")
        return estudiantes
    except UnicodeDecodeError:
        print(f"Error: problema de codificacion al leer '{ruta}'.")
    except Exception as e:
        print(f"Error inesperado: {e}")
        return estudiantes
    
    if filas_invalidas > 0:
        print(f"Advertencia: {filas_invalidas} filas invalidas omitidas.")

    return estudiantes

def decidir_carga(inventario_actual, estudiantes_nuevos):
    respuesta = input("¿Sobrescribir inventario actual? (S/N) ").strip().upper()

    if respuesta == "S":
        print("Inventario reemplazado por el cargado")
        return list(estudiantes_nuevos), "reemplazo"

    inventario_resultado = list(inventario_actual)
    for nuevo in estudiantes_nuevos:
        existente = next(
            (p for p in inventario_resultado
             if p["nombre"].lower() == nuevo["nombre"].lower()),
            None
        )
        if existente:
            existente["id"] += nuevo["id"]
            if existente["edad"] != nuevo["edad"]:
                existente["edad"] = nuevo["edad"]
        else:
            inventario_resultado.append(nuevo)

    print("Inventario fusionado correctamente.")
    return inventario_resultado, "fusión"


inventario = []


def accion_agregar():
    nombre = input("Nombre del estudiante: ").strip()
    if not nombre:
        print("Error: el nombre no puede estar vacío.")
        return

    try:
        id = float(input("ID: "))
        if id < 0:
            print("Error: La ID no puede ser negativo.")
            return
    except ValueError:
        print("Error: ID inválida.")
        return

    try:
        edad = int(input("Edad: "))
        if edad < 0:
            print("Error: la Edad no puede ser negativa.")
            return
    except ValueError:
        print("Error: Edad inválida.")
        return
    
    try:
        curso = int(input("Curso: "))
        if curso < 0:
            print("Error: la Edad no puede ser negativa.")
            return
    except ValueError:
        print("Error: curso inválida.")
        return
    
    estado = input("Estado del estudiante: ").strip()
    if not estado:
        print("Error: el estado no puede estar vacío.")
        return
    
    accion_agregar(inventario, nombre, id, edad, curso, estado)


def accion_mostrar():
    mostrar_inventario(inventario)


def accion_buscar():
    nombre = input("Nombre del estudiante a buscar: ").strip()
    id = buscar_estudiante(inventario, nombre)
    if id:
        print(f"\nEncontrado → Nombre: {id['nombre']} | "
              f"if: {id['id']} | Cantidad: {id['cantidad']}")
    else:
        print(f"Estudiante '{nombre}' no encontrado.")


def accion_actualizar():
    nombre = input("Nombre del estudiante a actualizar: ").strip()

    nuevo_edad = None
    nueva_curso = None
    nuevo_estado = None

    if input("¿Actualizar Edad? (S/N): ").strip().upper() == "S":
        try:
            nuevo_edad = float(input("Nuevo edad: "))
            if nuevo_edad < 0:
                print("Edad negativo ignorado.")
                nuevo_edad = None
        except ValueError:
            print("Edad inválido, no se actualiza.")

    if input("¿Actualizar curso? (S/N): ").strip().upper() == "S":
        try:
            nuevo_curso = int(input("Nuevo curso: "))
            if nuevo_curso < 0:
                print("Curso negativa ignorada.")
                nuevo_curso = None
        except ValueError:
            print("Curso inválida, no se actualiza.")

    if input("¿Actualizar Estado? (S/N): ").strip().upper() == "S":
        try:
            nuevo_estado = float(input("Nuevo Estado: "))
            if nuevo_estado:
                print("Estado invalido coloque activo/inactivo.")
        except ValueError:
            print("Estado inválido, no se actualiza.")

    actualizar_estudiante(inventario, nombre, nuevo_edad, nueva_curso, nuevo_estado)


def accion_eliminar():
    nombre = input("Nombre del estudiante a eliminar: ").strip()
    eliminar_estudiante(inventario, nombre)

def accion_guardar_csv():
    ruta = input("Ruta del archivo CSV (ej: inventario.csv): ").strip()
    if not ruta:
        ruta = "inventario.csv"
    guardar_csv(inventario, ruta)


def accion_cargar_csv():
    global inventario
    ruta = input("Ruta del archivo CSV a cargar: ").strip()
    if not ruta:
        print("Ruta vacía. Operación cancelada.")
        return

    estudiantes_nuevos = carga_csv(ruta)
    if not estudiantes_nuevos:
        print("No se cargaron los Estudiantes. Verifique el archivo.")
        return

    inventario, accion = decidir_carga(inventario, estudiantes_nuevos)
    print(f"\nResumen: {len(estudiantes_nuevos)} estudiante cargado | Acción: {accion}.")
    mostrar_inventario(inventario)


def mostrar_menu():
    print("        SISTEMA DE INVENTARIO")
    print("=" * 55)
    print("  1. Agregar estudiantes")
    print("  2. Mostrar inventario")
    print("  3. Buscar estudiantes")
    print("  4. Actualizar estudiantes")
    print("  5. Eliminar estudiantes")
    print("  7. Guardar CSV")
    print("  8. Cargar CSV")
    print("  9. Salir")
    print("=" * 55)


def procesar_opcion(opcion):
    if opcion == "1":
        accion_agregar()
    elif opcion == "2":
        accion_mostrar()
    elif opcion == "3":
        accion_buscar()
    elif opcion == "4":
        accion_actualizar()
    elif opcion == "5":
        accion_eliminar()
    elif opcion == "6":
        accion_guardar_csv()
    elif opcion == "8":
        accion_cargar_csv()
    elif opcion == "9":
        print("¡Hasta luego!")
        return False
    else:
        print("Opción inválida. Ingrese un número del 1 al 9.")
    return True


def ejecutar_menu():
    mostrar_menu()
    opcion = input("Seleccione una opción (1-9): ").strip()
    if procesar_opcion(opcion):
        ejecutar_menu()


def main():
    """Punto de entrada principal del sistema."""
    print("=" * 55)
    print("  BIENVENIDO AL SISTEMA DE ESTUDIANTES DE DATOS")
    print("=" * 55)
    ejecutar_menu()


if __name__ == "__main__":
    main()