from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "mi_llave_secreta_super_segura"

CODIGO_SECRETO = "1234" 

def inicializar_bd():
    conn = sqlite3.connect("maquillaje.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL,
        marca TEXT,
        categoria TEXT NOT NULL,
        imagen TEXT,
        stock INTEGER DEFAULT 20
    )
    """)
    conn.commit()
    conn.close()

inicializar_bd()

# 1. TIENDA PÚBLICA
@app.route("/")
def inicio():
    conn = sqlite3.connect("maquillaje.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos")
    lista_maquillaje = cursor.fetchall()
    conn.close()
    return render_template("index.html", maquillajes=lista_maquillaje)


# 2. PANEL PRIVADO (VER INVENTARIO)
@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        codigo_ingresado = request.form.get("codigo")
        if codigo_ingresado == CODIGO_SECRETO:
            conn = sqlite3.connect("maquillaje.db")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM productos")
            inventario = cursor.fetchall()
            conn.close()
            return render_template("admin.html", productos=inventario, autorizado=True)
        else:
            flash("Código incorrecto. Acceso denegado, bro.", "error")
            return render_template("admin.html", autorizado=False)
            
    return render_template("admin.html", autorizado=False)


# 3. ACCIÓN: AGREGAR
@app.route("/admin/agregar", methods=["POST"])
def agregar_producto():
    nombre = request.form["nombre"]
    precio = float(request.form["precio"])
    marca = request.form["marca"]
    categoria = request.form["categoria"]
    imagen = request.form["imagen"]
    stock = int(request.form["stock"])

    conn = sqlite3.connect("maquillaje.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO productos (nombre, precio, marca, categoria, imagen, stock)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (nombre, precio, marca, categoria, imagen, stock))
    conn.commit()
    conn.close()
    return redirect(url_for("inicio"))


# 4. PANTALLA: FORMULARIO PARA EDICIÓN
@app.route("/admin/editar/<int:id>")
def editar_producto(id):
    conn = sqlite3.connect("maquillaje.db")
    cursor = conn.cursor()
    # Buscamos solo el producto que tenga ese ID
    cursor.execute("SELECT * FROM productos WHERE id = ?", (id,))
    producto = cursor.fetchone()
    conn.close()
    
    # Mandamos los datos de ese producto a la nueva plantilla editar.html
    return render_template("editar.html", p=producto)


# 5. ACCIÓN: GUARDAR CAMBIOS REALIZADOS
@app.route("/admin/actualizar", methods=["POST"])
def actualizar_producto():
    id_producto = request.form["id"]
    nombre = request.form["nombre"]
    precio = float(request.form["precio"])
    marca = request.form["marca"]
    categoria = request.form["categoria"]
    imagen = request.form["imagen"]
    stock = int(request.form["stock"])

    conn = sqlite3.connect("maquillaje.db")
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE productos 
        SET nombre=?, precio=?, marca=?, categoria=?, imagen=?, stock=?
        WHERE id=?
    """, (nombre, precio, marca, categoria, imagen, stock, id_producto))
    conn.commit()
    conn.close()
    
    # Te regresa a la tienda pública para ver los cambios reflejados
    return redirect(url_for("inicio"))


# 6. ACCIÓN: ELIMINAR
@app.route("/admin/eliminar/<int:id>")
def eliminar_producto(id):
    conn = sqlite3.connect("maquillaje.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM productos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)