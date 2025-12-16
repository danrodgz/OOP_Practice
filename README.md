# Sistema de Reservas Hotel (Prueba Técnica Junior)

Este repositorio contiene una implementación robusta de un sistema de gestión de reservas hoteleras, diseñado siguiendo principios de Programación Orientada a Objetos (OOP) y "Clean Code".

## 📂 Estructura del Proyecto

* **`src/hotel_system.py`**: Lógica de negocio encapsulada (Clases `Cliente`, `ReservaHotel`, `Pago`).
* **`main.py`**: Punto de entrada de la aplicación y menú interactivo.
* **`tests/test_hotel_system.py`**: Pruebas unitarias automatizadas.

---

## 🏗️ Decisiones de Diseño y Arquitectura

Este proyecto no solo busca "funcionar", sino hacerlo de manera segura, mantenible y profesional. A continuación se detallan las decisiones técnicas tomadas:

### 1. Programación Defensiva (Fast Fail)

En lugar de permitir que se creen objetos con datos incorrectos, el sistema valida estrictamente toda la información de entrada.

* **Implementación**: Uso de `raise ValueError` al principio de los métodos.
* **Por qué**: Es mejor detener el programa inmediatamente y avisar del error, que permitir que una reserva tenga noches negativas o precios en cero, lo cual causaría errores lógicos difíciles de rastrear más adelante.

### 2. Validaciones Tempranas en el Constructor (`__init__`)

Un objeto nunca debería existir en un estado inválido.

* **Implementación**: Validamos el email, el nombre, las noches y el precio *antes* de asignar los atributos (`self.variable = ...`).
* **Por qué**: Garantizamos la **consistencia de datos**. Si tienes una instancia de `Cliente` en tu código, puedes estar 100% seguro de que tiene un email válido, sin necesidad de volver a verificarlo cada vez que lo uses.

### 3. Encapsulamiento de Estado

El estado de una reserva (creada -> confirmada -> pagada) es crítico y no debe modificarse arbitrariamente.

* **Implementación**: No existen "setters" públicos para el estado (ej. no hay `set_estado()`). El estado solo cambia a través de métodos de negocio como `confirmar()`, `cancelar()` o `procesar_pago()`.
* **Por qué**: Protege la lógica de negocio. Evita, por ejemplo, que una reserva se marque como "Pagada" si el pago no se procesó correctamente, o que se cancele una reserva que ya finalizó. Se asegura un flujo de estados coherente.

### 4. Uso de Type Hints (Tipado Estático)

Todo el código utiliza anotaciones de tipo de Python 3.

* **Implementación**: `def costo_total(self) -> float:` en lugar de `def costo_total(self):`.
* **Por qué**:
    1. **Autodocumentación**: Cualquier desarrollador sabe qué esperar (un número decimal) sin leer todo el código.
    2. **Prevención de Errores**: Permite que los IDEs (como VS Code) y herramientas como `mypy` detecten errores de tipo antes de ejecutar el programa.

### 5. Pruebas Unitarias Integradas

La calidad no es un accidente.

* **Implementación**: Se incluye un archivo `test_entrevista_jr.py` que prueba tanto los casos de exito ("Happy Path") como los casos de error (intentar pagar de menos, crear clientes sin nombre).
* **Por qué**: Facilita la refactorización. Si cambiamos la lógica interna en el futuro, podemos correr los tests para asegurarnos instantáneamente de que no rompimos nada.
