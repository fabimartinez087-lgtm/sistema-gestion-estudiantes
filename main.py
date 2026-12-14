import json
from pathlib import Path

# Archivo donde se guardará la información de los estudiantes.
ARCHIVO_DATOS = Path(__file__).with_name("estudiantes.json")


def cargar_estudiantes():
    """Lee los estudiantes guardados. Si el archivo no existe, inicia una lista vacía."""
    if ARCHIVO_DATOS.exists():
        try:
            with ARCHIVO_DATOS.open("r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
                return datos if isinstance(datos, list) else []
        except (json.JSONDecodeError, OSError):
            print("No se pudieron leer los datos. Se iniciará una lista vacía.")
    return []


def guardar_estudiantes(estudiantes):
    """Guarda la lista de estudiantes en formato JSON."""
    with ARCHIVO_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(estudiantes, archivo, ensure_ascii=False, indent=4)


def pedir_texto(mensaje):
    """Solicita un texto y evita que el usuario deje el campo vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo no puede quedar vacío.")


def buscar_por_id(estudiantes, identificacion):
    """Devuelve el estudiante que coincide con la identificación."""
    for estudiante in estudiantes:
        if estudiante["identificacion"] == identificacion:
            return estudiante
    return None


def registrar_estudiante(estudiantes):
    print("\n--- REGISTRAR ESTUDIANTE ---")
    identificacion = pedir_texto("Identificación: ")

    if buscar_por_id(estudiantes, identificacion):
        print("Ya existe un estudiante con esa identificación.")
        return

    nombre = pedir_texto("Nombre completo: ")
    edad = pedir_edad()
    curso = pedir_texto("Curso o carrera: ")
    correo = pedir_texto("Correo electrónico: ")

    nuevo_estudiante = {
        "identificacion": identificacion,
        "nombre": nombre,
        "edad": edad,
        "curso": curso,
        "correo": correo,
        "calificaciones": []
    }

    estudiantes.append(nuevo_estudiante)
    guardar_estudiantes(estudiantes)
    print("Estudiante registrado correctamente.")


def pedir_edad():
    while True:
        try:
            edad = int(input("Edad: "))
            if edad > 0:
                return edad
            print("La edad debe ser mayor que cero.")
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")


def mostrar_estudiantes(estudiantes):
    print("\n--- LISTA DE ESTUDIANTES ---")
    if not estudiantes:
        print("Todavía no hay estudiantes registrados.")
        return

    # El ciclo for recorre y muestra cada registro.
    for numero, estudiante in enumerate(estudiantes, start=1):
        promedio = calcular_promedio(estudiante["calificaciones"])
        promedio_texto = f"{promedio:.2f}" if promedio is not None else "Sin notas"
        print(
            f"{numero}. ID: {estudiante['identificacion']} | "
            f"Nombre: {estudiante['nombre']} | Edad: {estudiante['edad']} | "
            f"Curso: {estudiante['curso']} | Promedio: {promedio_texto}"
        )


def consultar_estudiante(estudiantes):
    print("\n--- BUSCAR ESTUDIANTE ---")
    identificacion = pedir_texto("Ingrese la identificación: ")
    estudiante = buscar_por_id(estudiantes, identificacion)

    if estudiante:
        mostrar_detalle(estudiante)
    else:
        print("No se encontró un estudiante con esa identificación.")


def mostrar_detalle(estudiante):
    promedio = calcular_promedio(estudiante["calificaciones"])
    print(f"\nIdentificación: {estudiante['identificacion']}")
    print(f"Nombre: {estudiante['nombre']}")
    print(f"Edad: {estudiante['edad']}")
    print(f"Curso: {estudiante['curso']}")
    print(f"Correo: {estudiante['correo']}")
    print(f"Calificaciones: {estudiante['calificaciones']}")
    if promedio is None:
        print("Promedio: Todavía no tiene calificaciones.")
    else:
        print(f"Promedio: {promedio:.2f}")
        # La nota mínima aprobatoria se establece en 7 sobre 10.
        if promedio >= 7:
            print("Estado académico: Aprobado")
        else:
            print("Estado académico: En proceso de recuperación")


def modificar_estudiante(estudiantes):
    print("\n--- MODIFICAR ESTUDIANTE ---")
    identificacion = pedir_texto("Identificación del estudiante: ")
    estudiante = buscar_por_id(estudiantes, identificacion)

    if not estudiante:
        print("No se encontró el estudiante.")
        return

    print("Deje el campo vacío si desea conservar el dato actual.")
    nuevo_nombre = input(f"Nombre ({estudiante['nombre']}): ").strip()
    nuevo_curso = input(f"Curso ({estudiante['curso']}): ").strip()
    nuevo_correo = input(f"Correo ({estudiante['correo']}): ").strip()

    if nuevo_nombre:
        estudiante["nombre"] = nuevo_nombre
    if nuevo_curso:
        estudiante["curso"] = nuevo_curso
    if nuevo_correo:
        estudiante["correo"] = nuevo_correo

    guardar_estudiantes(estudiantes)
    print("Información actualizada correctamente.")


def eliminar_estudiante(estudiantes):
    print("\n--- ELIMINAR ESTUDIANTE ---")
    identificacion = pedir_texto("Identificación del estudiante: ")
    estudiante = buscar_por_id(estudiantes, identificacion)

    if not estudiante:
        print("No se encontró el estudiante.")
        return

    confirmacion = input(
        f"¿Confirma eliminar a {estudiante['nombre']}? (s/n): "
    ).strip().lower()

    if confirmacion == "s":
        estudiantes.remove(estudiante)
        guardar_estudiantes(estudiantes)
        print("Estudiante eliminado.")
    else:
        print("Operación cancelada.")


def agregar_calificacion(estudiantes):
    print("\n--- REGISTRAR CALIFICACIÓN ---")
    identificacion = pedir_texto("Identificación del estudiante: ")
    estudiante = buscar_por_id(estudiantes, identificacion)

    if not estudiante:
        print("No se encontró el estudiante.")
        return

    while True:
        try:
            nota = float(input("Ingrese una calificación de 0 a 10: "))
            if 0 <= nota <= 10:
                estudiante["calificaciones"].append(nota)
                guardar_estudiantes(estudiantes)
                print("Calificación guardada correctamente.")
                break
            print("La calificación debe estar entre 0 y 10.")
        except ValueError:
            print("Ingrese un valor numérico válido.")


def calcular_promedio(calificaciones):
    """Calcula el promedio; devuelve None cuando no hay calificaciones."""
    if not calificaciones:
        return None
    return sum(calificaciones) / len(calificaciones)


def ver_promedio(estudiantes):
    print("\n--- PROMEDIO ACADÉMICO ---")
    identificacion = pedir_texto("Identificación del estudiante: ")
    estudiante = buscar_por_id(estudiantes, identificacion)

    if estudiante:
        mostrar_detalle(estudiante)
    else:
        print("No se encontró el estudiante.")


def mostrar_menu():
    print("\n========== SISTEMA DE GESTIÓN DE ESTUDIANTES ==========")
    print("1. Registrar estudiante")
    print("2. Mostrar todos los estudiantes")
    print("3. Buscar estudiante")
    print("4. Modificar estudiante")
    print("5. Eliminar estudiante")
    print("6. Registrar calificación")
    print("7. Consultar promedio y estado académico")
    print("0. Salir")


def main():
    estudiantes = cargar_estudiantes()

    # El ciclo while mantiene el menú activo hasta seleccionar salir.
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_estudiante(estudiantes)
        elif opcion == "2":
            mostrar_estudiantes(estudiantes)
        elif opcion == "3":
            consultar_estudiante(estudiantes)
        elif opcion == "4":
            modificar_estudiante(estudiantes)
        elif opcion == "5":
            eliminar_estudiante(estudiantes)
        elif opcion == "6":
            agregar_calificacion(estudiantes)
        elif opcion == "7":
            ver_promedio(estudiantes)
        elif opcion == "0":
            print("Gracias por utilizar el sistema.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
