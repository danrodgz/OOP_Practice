class Cliente:
    def __init__(self, nombre: str, email: str, activo: bool = True) -> None:
        if len(nombre) == 0:
            raise ValueError('Nombre no válido')
        if '@' not in email:
            raise ValueError('Email inválido')

        self.nombre = nombre
        self.email = email
        self.activo = activo

    def desactivar(self):
        self.activo = False

    def activar(self):
        self.activo = True

    def __str__(self) -> str:
        estado = 'activo' if self.activo else 'inactivo'
        return f'Cliente: {self.nombre.capitalize()} | Email: {self.email} | Estado: {estado}'

class ReservaHotel: 
    def __init__(self, codigo: str, cliente: Cliente, noches: int, precio_por_noche: float, estado: str = 'creada') -> None:
        if noches <= 0:
            raise ValueError('El número de noches debe ser mayor que 0')
        if precio_por_noche <= 0:
            raise ValueError('El precio por noche debe ser mayor que 0')
        if not cliente.activo:
            raise ValueError('Cliente Inactivo')

        self.codigo = codigo
        self.cliente = cliente
        self.noches = noches
        self.precio_por_noche = precio_por_noche
        self.estado = estado

    def costo_total(self) -> float:
        return self.noches * self.precio_por_noche

    def aplicar_descuento(self, porcentaje: float) -> None: 
        if self.estado != 'creada':
            raise ValueError('Estado no válido para aplicar descuento')
        if porcentaje <= 0 or porcentaje > 25:
            raise ValueError('Porcentaje de descuento inválido')

        nuevo_precio = self.precio_por_noche - (self.precio_por_noche * porcentaje / 100)

        if nuevo_precio <= 0:
            raise ValueError('El precio resultante no es válido')

        self.precio_por_noche = nuevo_precio

    def confirmar(self) -> None:
        if self.estado != 'creada':
            raise ValueError('No se puede confirmar el estado actual')
        self.estado = 'confirmada'
    
    def cancelar(self) -> None:
        if self.estado in ('creada', 'confirmada'):
            self.estado = 'cancelada'
        elif self.estado == 'cancelada':
            raise ValueError('La reserva ya está cancelada')

    def __str__(self):
        total = self.costo_total()
        return f'Código: {self.codigo} \nCliente: {self.cliente} \nNoches: {self.noches} \nPrecio por noche: ${self.precio_por_noche:,.2f} MXN. \nCosto Total: ${total:,.2f} MXN. \nEstado: {self.estado.capitalize()}'

class Pago:
    def __init__(self, reserva: ReservaHotel, monto: float, metodo: str, estado: str = 'pendiente'):
        if monto <= 0: 
            raise ValueError('El monto debe ser mayor que 0')
        if reserva.estado != 'confirmada':
            raise ValueError('La reserva no está confirmada')

        self.reserva = reserva
        self.monto = monto
        self.metodo = metodo
        self.estado = estado 

    def procesar(self) -> None: 
        if self.estado != 'pendiente':
            raise ValueError('El pago ya fue procesado')

        total = self.reserva.costo_total()

        if self.monto < total:
            raise ValueError('Monto insuficiente')
        if self.monto > total * 1.5:
            raise ValueError('Monto sospechoso')

        self.estado = 'completado'
        self.reserva.estado = 'pagada'

    def __str__(self) -> str:
        return f'Pago de ${self.monto:,.2f} MXN para reserva {self.reserva.codigo} | Método: {self.metodo.capitalize()} | Estado: {self.estado}'
