"""
Examen Programación Web - IPLACEX
Aplicación Flask con un menú principal y dos ejercicios:
  - Ejercicio 1: cálculo de compra de tarros de pintura con descuento por edad.
  - Ejercicio 2: inicio de sesión con dos usuarios registrados.

Autor: Bernardo Aguirre D.
"""

from flask import Flask, render_template, request

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Constantes del negocio
# ---------------------------------------------------------------------------
PRECIO_TARRO = 9000  # valor de cada tarro de pintura

# Usuarios registrados: usuario -> (contraseña, rol)
USUARIOS = {
    "juan": ("admin", "administrador"),
    "pepe": ("user", "usuario"),
}


# ---------------------------------------------------------------------------
# Funciones de lógica
# ---------------------------------------------------------------------------
def obtener_porcentaje_descuento(edad):
    """Devuelve el porcentaje de descuento según la edad.

    - Menores de 18: sin descuento (0%).
    - Entre 18 y 30 años, ambos incluidos: 15%.
    - Mayores de 30: 25%.
    """
    if edad < 18:
        return 0
    if edad <= 30:
        return 15
    return 25


def calcular_compra(nombre, edad, cantidad):
    """Calcula el total sin descuento, el descuento y el total a pagar."""
    total_sin_descuento = cantidad * PRECIO_TARRO
    porcentaje = obtener_porcentaje_descuento(edad)
    descuento = total_sin_descuento * porcentaje / 100
    total_a_pagar = total_sin_descuento - descuento
    return {
        "nombre": nombre,
        "cantidad": cantidad,
        "total_sin_descuento": total_sin_descuento,
        "porcentaje": porcentaje,
        "descuento": descuento,
        "total_a_pagar": total_a_pagar,
    }


def verificar_usuario(usuario, contrasena):
    """Valida las credenciales y devuelve el mensaje correspondiente."""
    if usuario in USUARIOS:
        clave_registrada, rol = USUARIOS[usuario]
        if contrasena == clave_registrada:
            return f"Bienvenido {rol} {usuario}", True
    return "Usuario o contraseña incorrectos", False


@app.template_filter("clp")
def formato_clp(valor):
    """Formatea un número como pesos chilenos: 67500 -> $67.500"""
    return "$" + f"{round(valor):,}".replace(",", ".")


# ---------------------------------------------------------------------------
# Rutas
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None
    datos = {"nombre": "", "edad": "", "cantidad": ""}

    if request.method == "POST":
        datos["nombre"] = request.form.get("nombre", "").strip()
        datos["edad"] = request.form.get("edad", "").strip()
        datos["cantidad"] = request.form.get("cantidad", "").strip()

        try:
            edad = int(datos["edad"])
            cantidad = int(datos["cantidad"])
            if not datos["nombre"]:
                error = "Debes ingresar un nombre."
            elif edad < 0 or cantidad <= 0:
                error = "La edad no puede ser negativa y la cantidad debe ser mayor a 0."
            else:
                resultado = calcular_compra(datos["nombre"], edad, cantidad)
        except ValueError:
            error = "La edad y la cantidad deben ser números enteros."

    return render_template("ejercicio1.html", datos=datos, resultado=resultado, error=error)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    exito = False
    usuario = ""

    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        contrasena = request.form.get("contrasena", "")
        mensaje, exito = verificar_usuario(usuario, contrasena)

    return render_template("ejercicio2.html", usuario=usuario, mensaje=mensaje, exito=exito)


if __name__ == "__main__":
    app.run(debug=True)
