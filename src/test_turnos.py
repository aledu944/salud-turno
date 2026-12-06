"""Pruebas unitarias de la cola de turnos."""

import unittest

from turnos import ColaTurnos, Paciente


class PruebasPrioridad(unittest.TestCase):
    def test_emergencia_tiene_la_prioridad_mas_alta(self):
        self.assertEqual(Paciente("A", "1", 30, emergencia=True).prioridad, 0)

    def test_adulto_mayor_y_embarazada_son_preferenciales(self):
        self.assertEqual(Paciente("B", "2", 60).prioridad, 1)
        self.assertEqual(Paciente("C", "3", 25, embarazada=True).prioridad, 1)

    def test_consulta_general(self):
        self.assertEqual(Paciente("D", "4", 40).prioridad, 2)


class PruebasColaTurnos(unittest.TestCase):
    def setUp(self):
        self.cola = ColaTurnos()

    def test_las_fichas_son_correlativas(self):
        self.assertEqual(self.cola.registrar(Paciente("A", "1", 30)), 1)
        self.assertEqual(self.cola.registrar(Paciente("B", "2", 30)), 2)

    def test_atiende_primero_por_prioridad(self):
        self.cola.registrar(Paciente("General", "1", 30))
        self.cola.registrar(Paciente("Mayor", "2", 70))
        self.cola.registrar(Paciente("Urgente", "3", 30, emergencia=True))
        orden = [self.cola.siguiente().paciente.nombre for _ in range(3)]
        self.assertEqual(orden, ["Urgente", "Mayor", "General"])

    def test_misma_prioridad_respeta_el_orden_de_llegada(self):
        self.cola.registrar(Paciente("Primero", "1", 30))
        self.cola.registrar(Paciente("Segundo", "2", 30))
        self.assertEqual(self.cola.siguiente().paciente.nombre, "Primero")

    def test_cola_vacia_devuelve_none(self):
        self.assertIsNone(self.cola.siguiente())

    def test_tiempo_de_espera_estimado(self):
        self.cola.registrar(Paciente("A", "1", 30))
        self.cola.registrar(Paciente("B", "2", 30))
        self.assertEqual(self.cola.tiempo_espera_estimado(10), {1: 0, 2: 10})


if __name__ == "__main__":
    unittest.main()
