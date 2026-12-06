"""Cola de turnos con prioridad para un centro de salud."""

from __future__ import annotations

import heapq
from dataclasses import dataclass, field
from itertools import count

EDAD_ADULTO_MAYOR = 60

PRIORIDAD_EMERGENCIA = 0
PRIORIDAD_PREFERENCIAL = 1
PRIORIDAD_GENERAL = 2

NOMBRES_PRIORIDAD = {
    PRIORIDAD_EMERGENCIA: "Emergencia",
    PRIORIDAD_PREFERENCIAL: "Preferencial",
    PRIORIDAD_GENERAL: "General",
}


@dataclass
class Paciente:
    nombre: str
    ci: str
    edad: int
    embarazada: bool = False
    emergencia: bool = False

    @property
    def prioridad(self) -> int:
        """Emergencias primero, luego adultos mayores y embarazadas, y al final el resto."""
        if self.emergencia:
            return PRIORIDAD_EMERGENCIA
        if self.edad >= EDAD_ADULTO_MAYOR or self.embarazada:
            return PRIORIDAD_PREFERENCIAL
        return PRIORIDAD_GENERAL


@dataclass(order=True)
class Turno:
    prioridad: int
    ficha: int
    paciente: Paciente = field(compare=False)

    @property
    def tipo(self) -> str:
        return NOMBRES_PRIORIDAD[self.prioridad]


class ColaTurnos:
    """Atiende por prioridad y, dentro de la misma prioridad, por orden de llegada."""

    def __init__(self) -> None:
        self._cola: list[Turno] = []
        self._fichas = count(1)

    def registrar(self, paciente: Paciente) -> int:
        ficha = next(self._fichas)
        heapq.heappush(self._cola, Turno(paciente.prioridad, ficha, paciente))
        return ficha

    def siguiente(self) -> Turno | None:
        return heapq.heappop(self._cola) if self._cola else None

    def pendientes(self) -> list[Turno]:
        return sorted(self._cola)

    def tiempo_espera_estimado(self, minutos_por_paciente: int = 15) -> dict[int, int]:
        """Minutos de espera estimados para cada ficha pendiente."""
        return {
            turno.ficha: posicion * minutos_por_paciente
            for posicion, turno in enumerate(self.pendientes())
        }

    def __len__(self) -> int:
        return len(self._cola)
