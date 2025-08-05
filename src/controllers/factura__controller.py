from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_controller import FlaskController
 
from src.models.productos import Productos
from src.models.clientes import Clientes
from src.models.vendedores import Vendedores
from src.models.facturas import Facturas

facturas_bp = Blueprint('facturas_bp', __name__)
class FacturasController(FlaskController):
    @facturas_bp.route('/formulario_factura', methods=['GET','POST'])
    def formulario_factura():
        cliente = Clientes.traer_clientes()
        vendedor = Vendedores.traer_vendedores()
        producto = Productos.traer_productos()
        if request.method == 'POST':
            fecha_hora = request.form.get('fecha_hora')
            fact_nombres_cliente = request.form.get('fact_nombres_cliente')
            fact_apellidos_cliente = request.form.get('fact_apellidos_cliente')
            fact_numero_cliente = request.form.get('fact_numero_cliente')
            fact_email_cliente = request.form.get('fact_email_cliente')
            fact_num_documento_cliente = request.form.get('fact_num_documento_cliente')
            fact_nombres_vendedor = request.form.get('fact_nombres_vendedor')
            fact_apellidos_vendedor = request.form.get('fact_apellidos_vendedor')
            fact_numero_vendedor = request.form.get('fact_numero_vendedor')
            fact_email_vendedor = request.form.get('fact_email_vendedor')
            fact_num_documento_vendedor = request.form.get('fact_num_documento_vendedor')
            fact_producto = request.form.get('fact_producto')
            fact_producto_precio = request.form.get('fact_producto_precio')
            cantidad_producto = request.form.get('cantidad_producto')
            total = request.form.get('total')
            factura = Facturas(fecha_hora,
                               fact_nombres_cliente,
                               fact_apellidos_cliente,
                               fact_numero_cliente,
                               fact_email_cliente,
                               fact_num_documento_cliente,
                               fact_nombres_vendedor,
                               fact_apellidos_vendedor,
                               fact_numero_vendedor,
                               fact_email_vendedor,
                               fact_num_documento_vendedor,
                               fact_producto,
                               fact_producto_precio,
                               cantidad_producto,
                               total)
            Facturas.crear_factura(factura)
            flash("Factura creada con exito")
        return render_template('formulario_factura.html',titulo='Generar factura', cliente = cliente, 
                               vendedor = vendedor,
                               producto = producto)
    
    @facturas_bp.route('/lista_facturas')
    def lista_facturas():
        try:
            facturas = Facturas.traer_facturas()
            return render_template('lista_facturas.html', titulo='Ver factruas', facturas = facturas)
        except:
            return render_template('lista_facturas.html', titulo='Error en la base de datos')
    
    @facturas_bp.route("/eliminar_factura/<id>", methods=['GET'])
    def eliminar_factura(id):
        if request.method == 'GET':
            try:
                Facturas.eliminar_factura(id)
            except:
                return redirect(url_for('facturas_bp.lista_facturas'))
            flash("Factura eliminada")
        return redirect(url_for('facturas_bp.lista_facturas'))