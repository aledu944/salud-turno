"""Demostración de la cola de turnos de SaludTurno."""

from turnos import ColaTurnos, Paciente


def main() -> None:
    cola = ColaTurnos()
    llegadas = [
        Paciente("Juan Mamani", "4567890", 34),
        Paciente("Rosa Quispe", "3456789", 67),
        Paciente("Carla Choque", "6789012", 28, embarazada=True),
        Paciente("Luis Condori", "5678901", 45),
        Paciente("Pedro Huanca", "7890123", 52, emergencia=True),
    ]

    print("Registro de fichas")
    for paciente in llegadas:
        ficha = cola.registrar(paciente)
        print(f"  Ficha {ficha:>2}  {paciente.nombre}")

    print("\nOrden de atención y espera estimada")
    esperas = cola.tiempo_espera_estimado(minutos_por_paciente=15)
    for turno in cola.pendientes():
        print(
            f"  Ficha {turno.ficha:>2}  {turno.paciente.nombre:<14}"
            f"  {turno.tipo:<12}  {esperas[turno.ficha]:>3} min"
        )

    print("\nAtendiendo")
    while (turno := cola.siguiente()) is not None:
        print(f"  Pasa la ficha {turno.ficha} ({turno.paciente.nombre})")


if __name__ == "__main__":
    main()
