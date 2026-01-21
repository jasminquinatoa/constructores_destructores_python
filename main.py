from servicios.servicio_archivo import ServicioArchivo

def main():
    print("=== Sistema de Gestión de Archivos ===")

    # Se crea el servicio principal
    servicio = ServicioArchivo()

    # Se crean archivos de ejemplo
    servicio.crear_archivo("datos.txt")
    servicio.crear_archivo("configuracion.cfg")

    print("\nArchivos en el sistema:")
    servicio.mostrar_archivos()

    print("\nFin del programa")
    print("Aquí los objetos dejan de existir y se ejecutan los destructores.")

if __name__ == "__main__":
    main()