# Constructores y Destructores en Python

## Descripción
Este proyecto demuestra el uso de constructores (__init__) y destructores (__del__)
en Python, utilizando una arquitectura basada en modelos y servicios.

El sistema simula la gestión de archivos, mostrando cuándo se crean y cuándo se
cierran automáticamente.

## Estructura del proyecto
- modelos/: contiene las clases principales del sistema.
- servicios/: contiene la lógica del sistema.
- main.py: punto de entrada del programa.

## Uso de __init__ y __del__
- El constructor (__init__) inicializa los datos del archivo.
- El destructor (__del__) se ejecuta cuando el objeto deja de existir y cierra el archivo.

## Ejecución
Ejecutar el archivo principal:

python main.py