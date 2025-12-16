import unittest
from src.hotel_system import Cliente, ReservaHotel, Pago

class TestSistemaReservas(unittest.TestCase):

    # --- Tests Cliente ---
    def test_cliente_creacion(self):
        c = Cliente("Ana", "ana@test.com")
        self.assertEqual(c.nombre, "Ana")
        self.assertEqual(c.email, "ana@test.com")
        self.assertTrue(c.activo)

    def test_cliente_nombre_vacio(self):
        with self.assertRaisesRegex(ValueError, "Nombre no válido"):
            Cliente("", "ana@test.com")

    def test_cliente_email_invalido(self):
        with self.assertRaisesRegex(ValueError, "Email inválido"):
            Cliente("Ana", "anatest.com")

    def test_cliente_desactivar(self):
        c = Cliente("Ana", "ana@test.com")
        c.desactivar()
        self.assertFalse(c.activo)
        c.activar()
        self.assertTrue(c.activo)

    # --- Tests ReservaHotel ---
    def test_reserva_creacion(self):
        c = Cliente("Ana", "ana@test.com")
        r = ReservaHotel("RES01", c, 2, 100.0)
        self.assertEqual(r.codigo, "RES01")
        self.assertEqual(r.estado, "creada")
        self.assertEqual(r.costo_total(), 200.0)

    def test_reserva_noches_negativas(self):
        c = Cliente("Ana", "ana@test.com")
        with self.assertRaisesRegex(ValueError, "El número de noches debe ser mayor que 0"):
            ReservaHotel("RES01", c, -1, 100.0)

    def test_reserva_cliente_inactivo(self):
        c = Cliente("Ana", "ana@test.com", activo=False)
        with self.assertRaisesRegex(ValueError, "Cliente Inactivo"):
            ReservaHotel("RES01", c, 1, 100.0)

    def test_reserva_descuento(self):
        c = Cliente("Ana", "ana@test.com")
        r = ReservaHotel("RES01", c, 1, 100.0)
        r.aplicar_descuento(10) # 10%
        self.assertEqual(r.precio_por_noche, 90.0)

    def test_reserva_confirmar(self):
        c = Cliente("Ana", "ana@test.com")
        r = ReservaHotel("RES01", c, 1, 100.0)
        r.confirmar()
        self.assertEqual(r.estado, "confirmada")

    # --- Tests Pago ---
    def test_pago_exitoso(self):
        c = Cliente("Ana", "ana@test.com")
        r = ReservaHotel("RES01", c, 1, 100.0)
        r.confirmar()
        p = Pago(r, 100.0, "tarjeta")
        p.procesar()
        self.assertEqual(p.estado, "completado")
        self.assertEqual(r.estado, "pagada")

    def test_pago_monto_insuficiente(self):
        c = Cliente("Ana", "ana@test.com")
        r = ReservaHotel("RES01", c, 1, 100.0)
        r.confirmar()
        p = Pago(r, 50.0, "tarjeta")
        with self.assertRaisesRegex(ValueError, "Monto insuficiente"):
            p.procesar()

if __name__ == "__main__":
    unittest.main()
