# Fase 5 - Evaluación Final POA: Problema 5

**Curso:** Fundamentos de Programación (213022)  
**Programa:** Ingeniería de Sistemas  
**Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)

---

## Descripción del problema

El problema consiste en registrar en una matriz las horas trabajadas por un equipo de lunes a viernes bajo el formato:

`[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]`

A partir de estos datos, la solución debe calcular el total de horas semanales por cada persona y clasificar su jornada laboral según el umbral de 40 horas.

---

## Requisitos de desarrollo

* **Matriz:** estructura con 4 recursos y valores numéricos correspondientes a las horas trabajadas cada día de la semana (lunes a viernes)
* **Módulos / Funciones:** lógica modular para calcular la suma total de horas semanales por recurso y clasificar su jornada laboral
* **Lógica de negocio:**
  * Si el total de horas semanales es mayor a `40`, clasificar como `"Sobretiempo"`
  * Si no excede el umbral (`<= 40`), clasificar como `"Horario estándar"`
* **Salida:** mostrar por consola el nombre de cada recurso, el total de horas semanales trabajadas y la clasificación de su jornada[cite: 4, 5]

---

## Estructura del proyecto

```text
solution/
├── matriz.py    # Solución en Python para el cálculo y clasificación de jornadas
└── README.md    # Documentación del problema y ejecución