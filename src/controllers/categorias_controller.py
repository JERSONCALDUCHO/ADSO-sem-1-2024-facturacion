from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_controller import FlaskController
from src.models.categorias import Categorias
from src.models.productos import Productos
from sqlalchemy.orm import sessionmaker, declarative_base
from src.models import session, Base

categorias_bp = Blueprint('categorias_bp', __name__)
class CategoriasController(FlaskController):
    @categorias_bp.route('/formulario_categoria', methods=['GET', 'POST'])
    def formulario_categoria():
        if request.method == 'POST':
            nombre_categoria = request.form.get('nombre_categoria')
            almacenar_categoria = Categorias(nombre_categoria)
            categoria_repetida = Categorias.traer_categoria_por_nombre(nombre_categoria)
            if categoria_repetida:
                return render_template('formulario_categoria.html',
                                       titulo='Crear categoria', 
                                       errorNombreCategoria= "No se puede repetir el nombre de una categoria",
                                       almacenar_categoria = almacenar_categoria)
            try:
                Categorias.crear_categoria(almacenar_categoria)
            except:
                return render_template('formulario_categoria.html',titulo='Error')
            flash("Categoria creada")
        return render_template('formulario_categoria.html',titulo='Crear categoria')
    
    @categorias_bp.route('/lista_categorias')
    def lista_categorias():
            categorias = Categorias.traer_categorias()
            return render_template('lista_categorias.html',titulo='Ver categorias', categorias = categorias)
    
    @categorias_bp.route("/eliminar_categoria/<id>", methods=['GET'])
    def eliminar_categoria(id):
        if request.method == 'GET':
            try:
                Categorias.eliminar_categoria(id)
            except:
                return redirect(url_for('categorias_bp.lista_categorias'))
            flash("Categoria eliminada")
        return redirect(url_for('categorias_bp.lista_categorias'))
    
    @categorias_bp.route("/editar_categoria/<id>", methods=['POST','GET'])
    def editar_categoria(id):
        categoria = Categorias.editar_categoria(id)
        if request.method == 'POST':
            categoria.nombre_categoria = request.form.get('nombre_categoria')
            categoria = Categorias.editar_categoria(id)
            flash("Nombre de categoria actualizado correctamente")
            return redirect(url_for("categorias_bp.lista_categorias"))
        return render_template('editar_categoria.html', titulo='Editar nombre categoria', categoria = categoria)
