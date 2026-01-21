from modelos.archivo_sistema import ArchivoSistema

class ServicioArchivo:
    """
    Clase que contiene la lógica del sistema.
    """

    # Constructor
    # Inicializa la lista de archivos del sistema
    def __init__(self):
        self.archivos = []

    # Crea un archivo usando el modelo ArchivoSistema
    def crear_archivo(self, nombre_archivo):
        archivo = ArchivoSistema(nombre_archivo)
        self.archivos.append(archivo)

    # Muestra los archivos creados y su estado
    def mostrar_archivos(self):
        for archivo in self.archivos:
            estado = "Abierto" if archivo.abierto else "Cerrado"
            print(f"Archivo: {archivo.nombre_archivo} - Estado: {estado}")