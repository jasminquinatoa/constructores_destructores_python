class ArchivoSistema:
    """
    Clase que representa un archivo del sistema.
    """

    # Constructor
    # Inicializa los atributos principales del archivo
    # nombre_archivo: nombre del archivo a gestionar
    # abierto: indica si el archivo está abierto o cerrado
    def __init__(self, nombre_archivo):
        self.nombre_archivo = nombre_archivo
        self.abierto = True
        print(f"Archivo '{self.nombre_archivo}' abierto correctamente.")

    # Método para cerrar el archivo manualmente
    def cerrar_archivo(self):
        if self.abierto:
            self.abierto = False
            print(f"Archivo '{self.nombre_archivo}' cerrado manualmente.")

    # Destructor
    # Se ejecuta cuando el objeto es eliminado de la memoria
    # Cierra el archivo automáticamente si aún estaba abierto
    def __del__(self):
        if self.abierto:
            print(
                f"Archivo '{self.nombre_archivo}' cerrado automáticamente "
                f"al finalizar el programa."
            )