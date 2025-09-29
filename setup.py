'''
Primero comenzamos con importar la librerias, las cuales nos permitiran hacer la creacion de las diferentes
peticiones solicitadas para la actividad.

Primero es necesario aclarar que las tres librerias implementadas, son librerias estandar de python, por consiguiente
hacen super sencillo la ejecucion del scrip, unicamente se requiere tener instalado python

os: es una libreria que nos permite hacer manipulacion de acciones propias del sistema operativo (os). Como lo es el
crear carpetas archivos y rutas.

subprocess: Segun la documentacion oficial de python, esta nos permite lanzar nuevos procesos, como el crear un entorno virtual (ven)

textwrap: Segun la documentacion nos proporciona algunas funciones de coveniencia, permitiendonos dar formato de texto al 
readme
'''

import os
import subprocess
import textwrap

'''
Primero que todo se procede a hacer una funcion, la cual sera la encargada de crear el entorno virtual que llevara por nombre dev_env
pero es necesario tener en cuenta una validacion de esto dado que si este entorno ya se encuentra creado, no se debe generar conflicto por esto.

Entonces primero verficamos y si env_name no existe en la carpeta raiz procedera a ejecutar un subproceso (subprocess.run) que sera el responsable de hacer
la creacion del entorno virtual, posterior a esto se ha se ejecutar el print donde se informa al usuario que el entorno virtual ha sido creado.

Por otro lado en caso de existir previamente dicho entorno virtual, se ha de notificar al usuario que dicho entorno virtual ya existe (else =D).
'''

def crear_virtualenv(env_name="dev_env"):
    if not os.path.exists(env_name):
        subprocess.run(["python", "-m", "venv", env_name])
        print("Entorno virtual " + env_name + " creado")
    else:
        print("El entorno virtual " + env_name + " ya existe")

'''
Como segunda estancia, creamos una funcion que nos ayude a la instalacion de dependencias en nuestro entorno virtual "dev_env"
pero aca hay algo que es sumamente crucial tener en cuenta, saber si es un sistema operativo windows o linux por eso esta el os.name == 'nt'
esto significa que si retorna nt significa que es windows, de lo contrario asumira que es linux o mac y ejecutara la parte del else.

Lo anterior, es con el objetivo de buscar el ejecutable pip dentro de los directorios del entorno virtual, en el caso de windows la ruta es env_name
directorio Scripts y dentro de este directorio busca el pip.exe

Asi mismo para mac o linux, directorio bin, ejecutable pip

Posterior a esto se crea un diccionario de nombre requerimientos, el cual contiene el nombre de las tres dependencias que nos han solicitado en 
caso estudio de la semana 3

posterior a esto implemetamos el gestor de contextos with, donde le decimos que abra un fichero llamado requerimientos.txt y este sera invocado bajo el nombre
de f (as f == es f =D). Dentro de esta parte se invoca el metodo .write donde le decimos  que en el txt, meta los stings del diccionario requerimientos

Por ultimo ejecutamos un subproceso (subprocess.run) en donde buscamos el ejecutable de instalacion de nuestro entorno virtual y le pasamos el resto
del comando para hacer la instalcion de las diferentes dependencias guardadas en requerimientos.txt
'''

def instalar_dependencias(env_name="dev_env"):
    pip_path = os.path.join(env_name, "Scripts", "pip") if os.name == "nt" else os.path.join(env_name, "bin", "pip")
    requerimientos = ["flask", "SQLAlchemy", "pytest"]

    #procedo a crear el documento de texto plano para plasmar los requerimientos
    with open("requerimientos.txt", "w") as f:
        f.write("\n".join(requerimientos))

    subprocess.run([pip_path, "install", "-r", "requerimientos.txt"])
    print("Se han instalado las dependencias necesarias y se ha creado el documento de requerimientos.txt")

'''
Ahora simplemente creamos los directorios que nos han solicitado en el anexo.
Comenzamos por crear un diccionario que contiene los nombres de los directorios solicitados. Despues simplemente recorremos cada elemento de 
nuestro diccionario y para cada uno de estos creamos el directorio con dicho nombre. esto se hace gracias a os.makedirs
'''

def crear_estructura_directorios():
    """Crea las carpetas del proyecto"""
    directorios = ["App", "Tests"]
    for d in directorios:
        os.makedirs(d, exist_ok=True)
        print("Carpeta " + d + " creada.")

'''
Por ultimo creamos una funcion para poder generar el archivo readme

esto lo hacemos basicmante gracias a textwrap.dedent, adentro colocamos el contenido y este tendra un formato decente, podemos colocar lo que queramos
para nuestro caso estudio decidimos colocar informacion en base el contexto con el que venimos trabajando.

en lo ultimo volvemos a implementar el gestor decontextos with para la creacion y escritura del readme.md
'''
def crear_readme():
    """Crea un archivo README.md con instrucciones básicas"""
    contenido = textwrap.dedent("""
    # Proyecto caso estudio XYZ

    ## Instalación
    ```bash
    python -m venv dev_env
    source dev_env/bin/activate   # En Linux/Mac
    dev_env\\Scripts\\activate    # En Windows
    pip install -r requirements.txt
    ```

    ## Ejecución
    ```bash
    python app/main.py
    ```

    ## Pruebas
    ```bash
    pytest
    ```
    """).strip()

    with open("README.md", "w") as f:
        f.write(contenido)
    
    print("Archivo README.md creado.")


'''
por ultimo la funcion main, en donde llamamos a todas nuestras funciones creadas y que estas se ejecuten segun lo planeado =D.
'''

def main():
    crear_virtualenv()
    instalar_dependencias()
    crear_estructura_directorios()
    crear_readme()
    print("Setup completado. Tu entorno de desarrollo está listo.")


if __name__ == "__main__":
    main()