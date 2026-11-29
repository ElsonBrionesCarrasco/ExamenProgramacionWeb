"""Examen - Programación Web con Flask.

Aplicación con un menú principal y dos ejercicios con formularios:
  - Ejercicio 1: cálculo de compra de tarros de pintura con descuento por edad.
  - Ejercicio 2: inicio de sesión con dos usuarios registrados.
"""
from flask import Flask, render_template, request

app = Flask(__name__)

# Regla de negocio del Ejercicio 1
PRECIO_TARRO = 9000
DESCUENTO_JOVEN = 0.15    # 18 a 30 años
DESCUENTO_ADULTO = 0.25   # más de 30 años

# Usuarios previamente registrados (Ejercicio 2)
USUARIOS = {
    "juan": {"clave": "admin", "rol": "Administrador"},
    "pepe": {"clave": "user", "rol": "Usuario"},
}


# ---------------------------------------------------------------- funciones
def obtener_descuento(edad):
    """Retorna el porcentaje de descuento según la edad."""
    if edad < 18:
        return 0
    if edad <= 30:
        return DESCUENTO_JOVEN
    return DESCUENTO_ADULTO


def calcular_compra(edad, cantidad):
    """Retorna (total sin descuento, monto de descuento, total a pagar)."""
    total = PRECIO_TARRO * cantidad
    descuento = total * obtener_descuento(edad)
    return total, descuento, total - descuento


def validar_usuario(nombre, clave):
    """Retorna el mensaje de bienvenida o None si las credenciales no son válidas."""
    usuario = USUARIOS.get(nombre.strip().lower())
    if usuario and usuario["clave"] == clave:
        return f"Bienvenido {usuario['rol']} {nombre.strip().lower()}"
    return None


# ------------------------------------------------------------------- rutas
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    datos = {}
    error = None
    resultado = None

    if request.method == "POST":
        datos = request.form
        nombre = request.form.get("nombre", "").strip()
        try:
            edad = int(request.form["edad"])
            cantidad = int(request.form["cantidad"])
        except (KeyError, ValueError):
            edad = cantidad = None

        if not nombre or edad is None or edad < 0 or cantidad is None or cantidad < 1:
            error = "Ingresa un nombre, una edad válida y al menos 1 tarro de pintura."
        else:
            total, descuento, total_pagar = calcular_compra(edad, cantidad)
            resultado = {
                "nombre": nombre,
                "total": round(total),
                "descuento": round(descuento),
                "total_pagar": round(total_pagar),
            }

    return render_template("ejercicio1.html", datos=datos, error=error, resultado=resultado)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    datos = {}
    mensaje = None
    correcto = False

    if request.method == "POST":
        datos = request.form
        mensaje = validar_usuario(request.form.get("usuario", ""),
                                  request.form.get("clave", ""))
        correcto = mensaje is not None
        if not correcto:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template("ejercicio2.html", datos=datos, mensaje=mensaje, correcto=correcto)


if __name__ == "__main__":
    app.run(debug=False)
