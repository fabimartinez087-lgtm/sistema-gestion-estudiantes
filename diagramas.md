# Diagramas de flujo – Sistema de Gestión de Estudiantes

Estos diagramas están escritos en Mermaid. GitHub puede mostrarlos al visualizar este archivo en modo Markdown.

## Diagrama general del sistema

```mermaid
flowchart TD
    A([Inicio]) --> B[Cargar estudiantes desde JSON]
    B --> C[Mostrar menú principal]
    C --> D{¿Qué opción selecciona?}
    D -->|1| E[Registrar estudiante]
    D -->|2| F[Mostrar estudiantes]
    D -->|3| G[Buscar estudiante]
    D -->|4| H[Modificar estudiante]
    D -->|5| I[Eliminar estudiante]
    D -->|6| J[Registrar calificación]
    D -->|7| K[Consultar promedio]
    E --> L[Guardar cambios en JSON]
    F --> C
    G --> C
    H --> L
    I --> L
    J --> L
    K --> C
    L --> C
    D -->|0| M([Fin])
    D -->|Otra opción| N[Mostrar mensaje de opción inválida]
    N --> C
```

## Diagrama de registro de estudiante

```mermaid
flowchart TD
    A([Inicio]) --> B[Solicitar identificación]
    B --> C{¿Ya existe la identificación?}
    C -->|Sí| D[Mostrar aviso de duplicado]
    D --> Z([Regresar al menú])
    C -->|No| E[Solicitar nombre, edad, curso y correo]
    E --> F{¿Los datos son válidos?}
    F -->|No| E
    F -->|Sí| G[Crear registro del estudiante]
    G --> H[Agregar registro a la lista]
    H --> I[Guardar archivo JSON]
    I --> J[Mostrar confirmación]
    J --> Z
```

## Diagrama de consulta de promedio

```mermaid
flowchart TD
    A([Inicio]) --> B[Solicitar identificación]
    B --> C[Buscar estudiante]
    C --> D{¿Se encontró?}
    D -->|No| E[Mostrar mensaje]
    E --> Z([Regresar al menú])
    D -->|Sí| F{¿Tiene calificaciones?}
    F -->|No| G[Mostrar que no tiene notas]
    F -->|Sí| H[Sumar notas y dividir para la cantidad]
    H --> I{¿Promedio es 7 o más?}
    I -->|Sí| J[Mostrar Aprobado]
    I -->|No| K[Mostrar En proceso de recuperación]
    G --> Z
    J --> Z
    K --> Z
```
