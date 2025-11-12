from flask import Flask, render_template, request, session, redirect
import random

app = Flask(__name__)

# Clave para manejar sesiones en Flask
app.secret_key = "clave_secreta"

# Ruta principal que muestra el formulario para ingresar datos
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        edad = request.form.get("edad")
        color = request.form.get("color")
        animal = request.form.get("animal")

        session['nombre'] = nombre
        session['edad'] = edad
        session['color'] = color
        session['animal'] = animal
        
        return redirect("/futuro")
    return render_template("index.html")
# Ruta para procesar los datos del formulario y almacenarlos en sesión
@app.route("/futuro", methods=["GET"])
def futuro():
    nombre = session.get('nombre')
    edad = session.get('edad')
    color = session.get('color')
    animal = session.get('animal')

    if not all([nombre, edad, color, animal]):
        return redirect("/")

    # Aquí puedes agregar lógica para generar una predicción basada en los datos
    mensaje_principal = "Encontrarás el verdadero amor en los próximos meses. Tu corazón se llenará de alegría."
    mensaje_color = "misterio y descubrimiento"
    mensaje_animal = "independencia y misterio"
    numero_suerte = random.randint(1, 99)

# Ruta para mostrar la predicción del futuro basada en los datos ingresados

    return render_template(
        "futuro.html",
        nombre=nombre,
        mensaje_principal=mensaje_principal,
        color=color,
        mensaje_color=mensaje_color,
        animal=animal,
        mensaje_animal=mensaje_animal,
        numero_suerte=numero_suerte,
        edad=edad
    )



if __name__ == "__main__":
   app.run(debug=True)



#ayuda 