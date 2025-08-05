from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_controller import FlaskController
from src.models.vendedores import Vendedores

vendedores_bp = Blueprint('vendedores_bp', __name__)
class VendedoresController(FlaskController):
    @vendedores_bp.route('/formulario_vendedor', methods=['GET', 'POST'])
    def formulario_vendedor():
        if request.method == 'POST':
            nombres_vendedor = request.form.get('nombres_vendedor')
            apellidos_vendedor = request.form.get('apellidos_vendedor')
            numero_vendedor = request.form.get('numero_vendedor')
            email_vendedor = request.form.get('email_vendedor')
            tipo_documento_vendedor = request.form.get('tipo_documento_vendedor')
            num_documento_vendedor = request.form.get('num_documento_vendedor')
            nacimiento_vendedor = request.form.get('nacimiento_vendedor')
            vendedor = Vendedores(nombres_vendedor,apellidos_vendedor,numero_vendedor,email_vendedor,tipo_documento_vendedor,num_documento_vendedor,nacimiento_vendedor)
            Vendedores.crear_vendedor(vendedor)
            flash("Vendedor creado")
        return render_template('formulario_vendedor.html',titulo='Crear Vendedor')
    
    @vendedores_bp.route('/lista_vendedores')
    def lista_vendedores():
        vendedores = Vendedores.traer_vendedores()
        return render_template('lista_vendedores.html',titulo='Ver vendedores', vendedores = vendedores)
    
    @vendedores_bp.route('/consultar_vendedor_documento_identidad/<num_documento_vendedor>')
    def consultar_vendedor_documento_identidad(num_documento_vendedor):
        vendedor = Vendedores.obtener_vendedor_por_documento_identidad(num_documento_vendedor)
        return vendedor
    
    @vendedores_bp.route("/eliminar_vendedor/<id>", methods=['GET'])
    def eliminar_vendedor(id):
        if request.method == 'GET':
            try:
                Vendedores.eliminar_vendedor(id)
            except:
                return redirect(url_for('vendedores_bp.lista_vendedores'))
            flash("vendedor eliminado")
        return redirect(url_for('vendedores_bp.lista_vendedores'))
    
    @vendedores_bp.route("/editar_vendedor/<id>", methods=['POST', 'GET'])
    def editar_vendedor(id):
        vendedor = Vendedores.editar_vendedor(id)
        if request.method == 'POST':
            vendedor.nombres_vendedor = request.form.get('nombres_vendedor')
            vendedor.apellidos_vendedor = request.form.get('apellidos_vendedor')
            vendedor.numero_vendedor = request.form.get('numero_vendedor')
            vendedor.email_vendedor = request.form.get('email_vendedor')
            vendedor = Vendedores.editar_vendedor(id)
            flash("Datos del vendedor actualizados correctamente")
            return redirect(url_for("vendedores_bp.lista_vendedores"))
        return render_template('editar_vendedor.html', titulo='Editar datos de vendedor', vendedor = vendedor)