# SaludTurno

Sistema de gestión de turnos para centros de salud públicos de El Alto.

## Problema

Para conseguir una ficha en un centro de salud público de El Alto hay que hacer fila desde la madrugada, sin saber si alcanzará. Los más perjudicados son los adultos mayores, las mujeres embarazadas y los trabajadores que pierden la jornada por una consulta corta. El personal de salud, por su parte, atiende saturado y sin datos sobre la demanda diaria.

SaludTurno asigna fichas con prioridad (emergencias, luego adultos mayores y embarazadas, y después el resto por orden de llegada) e informa a cada paciente cuánto tendrá que esperar.

## Modelo de proceso

Modelo iterativo-incremental. Cada incremento suma un módulo nuevo y cada iteración mejora lo ya construido con la retroalimentación del personal del centro.

| Incremento | Funcionalidad entregada |
|---|---|
| 1 | Registro de pacientes y emisión de fichas |
| 2 | Cola con prioridad y tiempo de espera estimado |
| 3 | Consulta del turno desde el celular |
| 4 | Reportes de demanda para la jefatura |

## Metodología de desarrollo

Scrum como marco de trabajo, con sprints de dos semanas. La jefatura del centro cumple el rol de Product Owner y en cada Sprint Review el personal de salud prueba la versión y propone ajustes. Como métodos se usan historias de usuario para los requisitos y TDD para la construcción.

## Áreas de la SWEBOK Guide V4.0

Requisitos, Diseño, Pruebas, Seguridad, Calidad y Gestión de la ingeniería de software.

## Estructura

```
src/
├── turnos.py        Paciente, Turno y ColaTurnos
├── main.py          Demostración con pacientes de ejemplo
└── test_turnos.py   Pruebas unitarias
```

## Cómo ejecutarlo

Requiere Python 3.9 o superior, sin dependencias externas.

```bash
python src/main.py
python -m unittest discover -s src -v
```
