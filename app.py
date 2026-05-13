# este es un ejemplo de una aplicacion web basica creada con Flask,
# en la cual se define una ruta y una funcion que devuelve un mensaje
# de bienvenida en formato HTML.
from flask import Flask
import os
from dotenv import load_dotenv
from db import get_connection

# crecion de la instancia
app = Flask(__name__)


@app.route("/home")
##cremos una funcion
def home():
    return """
<html>
<head>
    <title>Bienvenido a mi pagina web</title>       
</head>
<body>
    <h1>Bienvenido a mi pagina web</h1>
    <p>Esta es una aplicacion web basica creada con Flask.</p>          
</body>
</html>

"""
@app.route("/obtieneAlumnos")
def alumnos():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tb_alumno")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return str(rows)
    except Exception as e:
        return f"Error: {e}"


conn = get_connection()
print("Conexion OK")
conn.close()

##ejecucion de la aplicacion, con esto podemos ejecutar la aplicacion y
# ver el resultado en el navegador, con la direccion http://
if __name__ == "__main__":
    app.run(debug=True)
