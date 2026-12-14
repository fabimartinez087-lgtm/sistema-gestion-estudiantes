# Sistema de Gestión de Estudiantes

Proyecto académico desarrollado en Python para registrar y administrar información básica de estudiantes.

## Requisitos
- Python 3 instalado.
- Visual Studio Code.
- Extensión de Python para VS Code (recomendada).

No requiere instalar paquetes externos: utiliza módulos incluidos en Python.

## Cómo ejecutar
1. Descargue o clone este repositorio.
2. Abra la carpeta `sistema_gestion_estudiantes` en Visual Studio Code.
3. Abra el archivo `main.py`.
4. Ejecute el archivo con el botón **Run Python File** o desde la terminal:

```bash
python main.py
```

En algunos equipos Windows puede ser necesario usar:

```bash
py main.py
```

## Funcionalidades
1. Registrar estudiantes.
2. Mostrar todos los estudiantes.
3. Buscar por identificación.
4. Modificar nombre, curso y correo.
5. Eliminar registros con confirmación.
6. Registrar calificaciones de 0 a 10.
7. Calcular promedio y mostrar estado académico.

Los datos se guardan automáticamente en `estudiantes.json`, en la misma carpeta del programa.

## Estructuras de programación utilizadas
- Condicionales `if`, `elif` y `else`.
- Ciclos `while` y `for`.
- Funciones para separar las tareas.
- Listas y diccionarios para organizar los datos.
- Manejo de errores con `try/except`.
- Lectura y escritura de archivos JSON.

## Regla académica configurable
El programa considera 7/10 como nota mínima aprobatoria. Si la institución utiliza otra escala o nota mínima, se debe modificar la condición indicada en `mostrar_detalle()`.

## Contenido del proyecto
- `main.py`: código fuente.
- `diagramas.md`: diagramas de flujo en Mermaid.
- `informe.md`: borrador de informe académico.
- `guion_videos.md`: guía para grabar los videos.
- `estudiantes.json`: se crea automáticamente al guardar el primer estudiante.

## Prueba rápida sugerida
Registre un estudiante de prueba, consulte la lista, agregue dos calificaciones, revise el promedio, cierre el programa y vuelva a abrirlo para comprobar que los datos permanecen guardados.

Use datos ficticios en las demostraciones y no publique información personal real de estudiantes.
