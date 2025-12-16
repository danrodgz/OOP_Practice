from src.hotel_system import Cliente, ReservaHotel

def menu():
    print("--- 🏨 Sistema de Reservas Interactivo ---")
    while True:
        print("\n1. Crear Cliente")
        print("2. Crear Reserva")
        print("3. Salir")
        
        try:
            opcion = input("Elige una opción: ")
            
            if opcion == "1":
                nom = input("Nombre: ")
                mail = input("Email: ")
                c = Cliente(nom, mail)
                print(f"✅ Cliente creado: {c}")
                
            elif opcion == "2":
                # Simplificación: Creamos un cliente temporal si no existe lógica de persistencia
                nom = input("Nombre del Cliente para la reserva: ")
                mail = input("Email del Cliente: ")
                c = Cliente(nom, mail)
                
                cod = input("Código Reserva: ")
                noches = int(input("Noches: "))
                precio = float(input("Precio por noche: "))
                
                r = ReservaHotel(cod, c, noches, precio)
                print(f"✅ Reserva Creada:\n{r}")
                
            elif opcion == "3":
                print("Adiós! 👋")
                break
            else:
                print("Opción no válida.")
                
        except ValueError as e:
            print(f"❌ Error: {e}")
        except Exception as e:
            print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    menu()
