from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_controller import FlaskController
from src.models.clientes import Clientes


clientes_bp = Blueprint('clientes_bp', __name__)
class ClientesController(FlaskController):
    @clientes_bp.route('/formulario_cliente', methods=['GET','POST'])
    def formulario_cliente():
        if request.method == 'POST':
            nombres_cliente = request.form.get('nombres_cliente')
            apellidos_cliente = request.form.get('apellidos_cliente')
            numero_cliente = request.form.get('numero_cliente')
            email_cliente = request.form.get('email_cliente')
            tipo_documento_cliente = request.form.get('tipo_documento_cliente')
            num_documento_cliente = request.form.get('num_documento_cliente')
            nacimiento_cliente = request.form.get('nacimiento_cliente')
            cliente = Clientes(nombres_cliente,apellidos_cliente,numero_cliente,email_cliente,tipo_documento_cliente,num_documento_cliente,nacimiento_cliente)
            Clientes.crear_cliente(cliente)
            flash("Cliente creado correctamente")
        return render_template('formulario_cliente.html',titulo='Crear Cliente')
    
    @clientes_bp.route('/lista_clientes')
    def lista_clientes():
        try:
            clientes = Clientes.traer_clientes()
            return render_template('lista_clientes.html',titulo='Ver clientes', clientes = clientes)
        except:
            return render_template('lista_clientes.html',titulo='Error de conexión a la base de datos')  
    
    @clientes_bp.route('/consultar_cliente_documento_identidad/<num_documento_cliente>')
    def consultar_cliente_documento_identidad(num_documento_cliente):
        cliente = Clientes.obtener_cliente_por_documento_identidad(num_documento_cliente)
        return cliente
    
    @clientes_bp.route("/eliminar_cliente/<id>", methods=['GET'])
    def eliminar_cliente(id):
        if request.method == 'GET':
            try:
                Clientes.eliminar_cliente(id)
            except:
                return redirect(url_for('clientes_bp.lista_clientes'))
            flash("Cliente eliminado")
        return redirect(url_for('clientes_bp.lista_clientes'))
    
    @clientes_bp.route("/editar_cliente/<id>", methods=['POST', 'GET'])
    def editar_cliente(id):
        cliente = Clientes.editar_cliente(id)
        if request.method == 'POST':
            cliente.nombres_cliente = request.form.get('nombres_cliente')
            cliente.apellidos_cliente = request.form.get('apellidos_cliente')
            cliente.numero_cliente = request.form.get('numero_cliente')
            cliente.email_cliente = request.form.get('email_cliente')
            cliente = Clientes.editar_cliente(id)
            flash("Datos del cliente actualizados correctamente")
            return redirect(url_for("clientes_bp.lista_clientes"))
        return render_template('editar_cliente.html', titulo='Editar datos del cliente', cliente = cliente)
