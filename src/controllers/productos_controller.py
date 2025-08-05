from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_controller import FlaskController
from src.models.productos import Productos
from src.models.categorias import Categorias

productos_bp = Blueprint('productos_bp', __name__)
class ProductosController(FlaskController):
    @productos_bp.route('/formulario_producto', methods=['GET','POST'])
    def formulario_producto():
        categorias = Categorias.traer_categorias() 
        if request.method == 'POST':
            codigo = request.form.get('codigo')
            descripcion = request.form.get('descripcion')
            cantidad_inventario = request.form.get('cantidad_inventario')        
            precio_unitario = request.form.get('precio_unitario')
            unidad_medida = request.form.get('unidad_medida')
            id_categoria = request.form.get('categoria')
            producto_almacenar = Productos(codigo,descripcion,cantidad_inventario,precio_unitario,unidad_medida,id_categoria)
            producto_repetido = Productos.traer_producto_por_descripcion(descripcion)
            codigo_repetido = Productos.traer_producto_por_codigo(codigo)
            if codigo_repetido:
                return render_template('formulario_producto.html'
                                   ,titulo='Crear un producto'
                                   ,errorCodigoProducto = "El codigo no se puede repetir"
                                   ,categorias = categorias
                                   ,producto_almacenar = producto_almacenar)
            try:
                Productos.crear_producto(producto_almacenar)
            except:
                return render_template('formulario_producto.html',titulo='Error al registrar en la base de datos', categorias = categorias)
            if producto_repetido or codigo_repetido:
                return render_template('formulario_producto.html'
                                   ,titulo='Crear un producto'
                                   ,errorProducto = "No se puede repetir la descripcion"
                                   ,categorias = categorias
                                   ,producto_almacenar = producto_almacenar)
            try:
                Productos.crear_producto(producto_almacenar)
            except:
                return render_template('formulario_producto.html',titulo='Error al registrar en la base de datos', categorias = categorias)
            flash("Producto creado")
        return render_template('formulario_producto.html',titulo='Crear Producto', categorias = categorias)

    @productos_bp.route('/lista_productos')
    def lista_productos():
        try:
            productos = Productos.traer_productos()
            return render_template('lista_productos.html',titulo='Ver productos', productos = productos)
        except:
            return render_template('lista_productos.html',titulo='Error de conexion con la base de datos')
    
    @productos_bp.route("/eliminar_producto/<id>", methods=['GET'])
    def eliminar_producto(id):
        if request.method == 'GET':
            try:
                Productos.eliminar_producto(id)
            except: 
                return redirect(url_for('productos_bp.lista_productos'))
            flash("Producto eliminado")
        return redirect(url_for('productos_bp.lista_productos'))
    
    @productos_bp.route("/editar_producto/<id>", methods=['POST', 'GET'])
    def editar_producto(id):
        producto = Productos.editar_producto(id)
        if request.method == 'POST':
            producto.codigo = request.form.get('codigo')
            producto.descripcion = request.form.get('descripcion')
            producto.cantidad_inventario = request.form.get('cantidad_inventario')        
            producto.precio_unitario = request.form.get('precio_unitario')
            producto = Productos.editar_producto(id)
            flash("Producto editado correctamente")
            return redirect(url_for("productos_bp.lista_productos"))
        return render_template('editar_producto.html', titulo='Editar producto', producto = producto)
    
    @productos_bp.route('/consultar_producto_descripcion/<descripcion>')
    def consultar_producto_descripcion(descripcion):
        producto = Productos.obtener_producto_por_descripcion(descripcion)
        return producto
