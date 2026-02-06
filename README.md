# Student Attendance Report

## Descripción general

Este proyecto resuelve el problema de identificar a los estudiantes que más asisten a clases, a partir de un archivo de entrada que contiene comandos de registro de estudiantes y de presencias en la universidad.

La solución fue diseñada para ser representativa del código que se escribiría en un proyecto real, priorizando claridad, separación de responsabilidades, consistencia en las decisiones de modelamiento y un enfoque explícito en el testing y la comunicación técnica.

---

## Enfoque y comprensión del problema

El sistema procesa un archivo de entrada línea por línea. Cada línea corresponde a uno de los siguientes comandos:

- `Student <nombre>`: registra un nuevo estudiante en el sistema.
- `Presence <nombre> <día> <hora_inicio> <hora_fin> <sala>`: registra una presencia del estudiante en la universidad.

A partir de estos datos, el sistema genera un reporte final que lista a todos los estudiantes registrados, indicando:

- el total de minutos acumulados de presencia
- la cantidad de días distintos en los que asistieron a la universidad

El reporte se ordena de mayor a menor según la cantidad total de minutos.

Todas las presencias cuya duración sea menor a 5 minutos son descartadas explícitamente.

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

Se decidió modelar explícitamente los conceptos centrales del problema (estudiante, presencia y servicio de asistencia) en lugar de resolver todo con estructuras primitivas o una única función.

Este enfoque permite:

- Representar el dominio de manera más clara y cercana al problema real.
- Encapsular reglas de negocio en un solo lugar.
- Facilitar futuras extensiones (por ejemplo, nuevos tipos de reportes o validaciones adicionales).
- Mejorar la legibilidad y mantenibilidad del código.

Si bien una solución más simple también habría sido válida, esta decisión fue intencional para reflejar cómo se estructuraría una solución en un entorno de trabajo real.

### Registro explícito de estudiantes

Se decidió **no auto-registrar estudiantes** cuando se recibe una presencia de un estudiante no declarado previamente.

Aunque auto-registrar también era una opción válida, esta decisión se tomó para mantener coherencia con el enunciado, que indica que los estudiantes se registran explícitamente con el comando `Student`.

Además:

- Evita la creación de registros “fantasma”.
- Garantiza que el reporte incluya únicamente estudiantes declarados de forma intencional.
- Facilita la trazabilidad de los datos y el razonamiento sobre el estado del sistema.

### Separación de responsabilidades

La solución está organizada en componentes con responsabilidades bien definidas:

- El **parser** se encarga de interpretar y validar el formato del input.
- El **servicio de dominio** concentra las reglas de negocio (cálculo de minutos, descarte de presencias cortas, conteo de días).
- Las **entidades de dominio** representan conceptos centrales del problema.
- El **reporte** se genera de forma independiente a la lógica de negocio.
- Las **utilidades** agrupan validaciones y cálculos reutilizables.

Esta separación permite que cada parte del sistema sea fácilmente testeable y modificable sin afectar al resto.

---

## Estructura del proyecto

El proyecto está estructurado como un paquete explícito de Python bajo `src/`:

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
input.txt
.gitignore
README.md
requirements.txt
```

---

## Archivo de entrada

El proyecto incluye un archivo `input.txt` en la raíz del repositorio que sirve como ejemplo del formato esperado y permite ejecutar la aplicación de forma inmediata.

Este archivo contiene comandos representativos del problema, incluyendo casos válidos y presencias que deben ser descartadas por tener una duración menor a 5 minutos.

El sistema no depende de este archivo en particular y puede procesar cualquier archivo que respete el mismo formato.

---

## Testing

El proyecto incluye tests unitarios que cubren:

- Parsing de comandos válidos e inválidos.
- Reglas de negocio principales.
- Escenarios límite (por ejemplo, múltiples presencias en un mismo día).
- Cálculo de tiempo y validaciones.

Los tests están diseñados para ser claros, rápidos y fáciles de mantener.

Para ejecutar las pruebas:

```bash
export PYTHONPATH=.
pytest
```

El proyecto se ejecuta agregando el directorio raíz al `PYTHONPATH`, ya que la solución está organizada como un paquete explícito bajo `src/`.

---

## Ejecución del programa

El programa se ejecuta indicando el archivo de entrada como parámetro:

```bash
python src/main.py input.txt
```

El resultado se imprime por salida estándar siguiendo el formato especificado en el enunciado.

---

## Conclusión

Aunque el problema es acotado, la solución prioriza buenas prácticas de ingeniería de software: modelamiento intencional, estructura mantenible, testing y comunicación clara de decisiones.

El objetivo fue reflejar cómo se abordaría este tipo de problema en un proyecto real, más allá de simplemente obtener el resultado correcto.
