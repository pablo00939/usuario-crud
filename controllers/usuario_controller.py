from flask import Blueprint, render_template, request, redirect
from models import usuario

usuario_bp = Blueprint("usuario", __name__)

@usuario_bp.route("/")
def index():
    usuarios = usuario.obtener_todos()
    return render_template("index.html", usuarios=usuarios)

@usuario_bp.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        nombre = request.form["nombre"]
        correo = request.form["correo"]
        usuario.crear_usuario(nombre, correo)
        return redirect("/")
    return render_template("crear.html")

@usuario_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    u = usuario.obtener_por_id(id)
    if request.method == "POST":
        nombre = request.form["nombre"]
        correo = request.form["correo"]
        usuario.actualizar_usuario(id, nombre, correo)
        return redirect("/")
    return render_template("editar.html", usuario=u)

@usuario_bp.route("/eliminar/<int:id>")
def eliminar(id):
    usuario.eliminar_usuario(id)
    return redirect("/")
