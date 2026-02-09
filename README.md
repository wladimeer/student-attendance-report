# Student Attendance Report

## Descripción general

Este proyecto resuelve el problema de identificar a los estudiantes que más asisten a clases, a partir de un archivo de entrada que contiene comandos de registro de estudiantes y de presencias en la universidad.

La solución fue diseñada de manera intencional para ser representativa del código que se escribiría en un proyecto real. El foco no estuvo únicamente en resolver el problema, sino en **cómo abordarlo**, priorizando claridad, separación de responsabilidades, modelamiento explícito del dominio, testing y comunicación técnica de las decisiones tomadas.

---

## Cómo abordé el problema

El primer paso fue entender el problema como un **flujo de datos con reglas de negocio claras**:

1. Existe un input secuencial que describe eventos (registro de estudiantes y presencias).
2. Hay reglas explícitas que determinan qué información es válida y cómo se acumula.
3. El resultado final es un reporte agregado y ordenado.

A partir de esto, decidí separar el sistema en capas simples pero bien definidas:

- Parsing y validación de formato
- Dominio y reglas de negocio
- Generación de reporte
- Orquestación de la ejecución

Esta separación permite razonar sobre cada parte de forma independiente, facilita el testing y hace que el código sea más fácil de extender o modificar.

---

## Enfoque y comprensión del problema

El sistema procesa un archivo de entrada línea por línea. Cada línea corresponde a uno de los siguientes comandos:

- `Student <nombre>`: registra un nuevo estudiante en el sistema.
- `Presence <nombre> <día> <hora_inicio> <hora_fin> <sala>`: registra una presencia del estudiante en la universidad.

A partir de estos datos, el sistema genera un reporte final que lista a todos los estudiantes registrados, indicando:

- el total de minutos acumulados de presencia
- la cantidad de días distintos en los que asistieron a la universidad

El reporte se ordena de mayor a menor según la cantidad total de minutos.

Todas las presencias cuya duración sea menor a **5 minutos** son descartadas explícitamente.

---

## Casos cubiertos por la solución

La aplicación contempla explícitamente los siguientes comportamientos:

- Registro explícito de estudiantes mediante el comando `Student`.
- Inclusión en el reporte de estudiantes sin presencias registradas.
- Registro de múltiples presencias por estudiante.
- Cálculo correcto de minutos a partir de intervalos horarios en formato de 24 horas.
- Conteo de días únicos asistidos, incluso cuando un estudiante tiene múltiples presencias el mismo día.
- Descarte de presencias con duración menor a 5 minutos.
- Ordenamiento del reporte por total de minutos de mayor a menor.
- Ignorar líneas inválidas o comandos no reconocidos sin interrumpir el procesamiento del archivo.

---

## Decisiones de diseño y razonamiento

### Modelamiento del dominio

Se decidió modelar explícitamente los conceptos centrales del problema en lugar de resolver todo con estructuras primitivas o una única función.

- **Presence** fue modelado como un _Value Object_ utilizando `@dataclass(frozen=True)`, ya que representa un registro inmutable sin comportamiento propio. Una presencia, una vez creada, no cambia.
- **Student** fue modelado como una **entidad mutable**, responsable de acumular minutos y días asistidos. Se utilizó `@dataclass` sin congelarlo, manteniendo su comportamiento encapsulado.

Esta distinción hace explícita la intención del modelo y reduce errores al reforzar qué objetos pueden mutar y cuáles no.

---

### Uso de `AttendanceService`

Se introdujo la clase `AttendanceService` como una capa de aplicación que concentra las reglas de negocio principales:

- Registro de estudiantes
- Registro de presencias
- Descarte de presencias inválidas o demasiado cortas
- Acumulación de minutos y días asistidos

Esta decisión evita que la lógica de negocio quede dispersa entre el parser, las entidades o el punto de entrada (`main`). Centralizar estas reglas facilita el testing, mejora la legibilidad y permite que el sistema evolucione sin romper responsabilidades.

---

### Encapsulación del estado del servicio

El estado interno del servicio (`students`) se mantiene como un atributo privado
por convención y se expone únicamente a través de métodos de lectura. Esto evita
acoplar a los consumidores a la estructura interna del servicio y facilita
cambios futuros (por ejemplo, persistencia o cache) sin afectar el resto del
sistema.

Los tests y el punto de entrada (`main`) interactúan exclusivamente a través de
la API pública del servicio, reforzando la separación entre comportamiento
observable e implementación interna.

---

### Registro explícito de estudiantes

Se decidió **no auto-registrar estudiantes** cuando se recibe una presencia de un estudiante no declarado previamente.

Aunque auto-registrar también era una opción válida, esta decisión se tomó para mantener coherencia con el enunciado, que indica que los estudiantes se registran explícitamente con el comando `Student`.

Esto:

- Evita la creación de registros implícitos o "fantasma".
- Garantiza que el reporte incluya únicamente estudiantes declarados de forma intencional.
- Facilita el razonamiento sobre el estado del sistema.

---

### Validación de formato vs validación de negocio

El **parser valida únicamente el formato del input** (estructura del comando, rango de días, formato de horas).

No se realizan validaciones de negocio en esta capa, por ejemplo:

- verificar si el estudiante existe al registrar una presencia

Estas reglas se delegan explícitamente al servicio de dominio. Esta separación fue intencional para mantener el parser simple y enfocado solo en interpretar el input.

---

### Cálculo de minutos

La función `calculate_minutes` calcula la diferencia entre dos horas y **acepta casos límite**
como `start == end`, devolviendo `0` minutos.

Este comportamiento es intencional: `calculate_minutes` es una utilidad pura de bajo
nivel y no contiene reglas de negocio. Las validaciones de dominio (por ejemplo, el
descarte de presencias con duración menor a 5 minutos o rangos inválidos) se aplican
en capas superiores del sistema.

Este enfoque permite mantener la función simple, reutilizable y fácilmente testeable
de forma aislada.

Se utilizó inicialmente una constante explícita para evitar números mágicos, aunque
en este contexto podría omitirse sin afectar la claridad del código.

---

### Conteo de días asistidos

Para contar los días distintos en los que un estudiante asistió a la universidad se utilizó un `set`.

Esta estructura:

- Garantiza unicidad de forma natural.
- Evita lógica adicional para deduplicar días.
- Hace explícita la intención del modelo.

---

### Qué no se decidió modelar

De forma intencional, la solución **no modela** aspectos que no fueron solicitados explícitamente en el enunciado, tales como:

- Solapamientos de presencias en un mismo día.
- Validaciones sobre salas.
- Presencias que crucen medianoche.
- Conflictos o inconsistencias temporales.

Estas decisiones se tomaron para mantener el alcance alineado con el problema planteado y evitar sobreingeniería.

---

## Testing

La solución cuenta con un enfoque explícito en testing:

- Tests unitarios para parsing y validaciones.
- Tests de reglas de negocio del dominio.
- Tests de utilidades puras.
- Un **test de integración** que valida el flujo completo desde el input hasta el reporte final.

Este enfoque permite asegurar que las distintas capas del sistema funcionan correctamente tanto de forma aislada como en conjunto.

Para ejecutar las pruebas:

```bash
export PYTHONPATH=.
pytest
```

---

## Estructura del proyecto

El proyecto está organizado como un paquete explícito de Python bajo `src/`:

```
src/
├── __init__.py
├── main.py
├── parser.py
├── report.py
├── domain/
│   ├── __init__.py
│   ├── student.py
│   ├── presence.py
│   └── service.py
├── utils/
│   ├── __init__.py
│   ├── time_utils.py
│   └── validators.py
tests/
├── __init__.py
├── test_parser.py
├── test_service.py
├── test_time_utils.py
├── test_validators.py
├── test_report.py
├── test_integration.py
input.txt
.gitignore
README.md
requirements.txt
```

---

## Archivo de entrada

El proyecto incluye un archivo `input.txt` como ejemplo del formato esperado. El sistema no depende de este archivo en particular y puede procesar cualquier archivo que respete el mismo formato.

---

## Ejecución del programa

Antes de ejecutar el programa, es necesario agregar el directorio raíz al `PYTHONPATH`, ya que la solución está organizada como un paquete explícito bajo `src/`:

```bash
export PYTHONPATH=.
python src/main.py input.txt
```

El resultado se imprime por salida estándar siguiendo el formato especificado en el enunciado.

---

## Conclusión

Aunque el problema es acotado, la solución prioriza buenas prácticas de ingeniería de software: modelamiento intencional, estructura mantenible, separación clara de responsabilidades, testing y comunicación explícita del razonamiento detrás de cada decisión.

El objetivo fue reflejar cómo se abordaría este tipo de problema en un proyecto real, más allá de simplemente obtener el resultado correcto.
