from flask import Flask
from src.controllers.productos_controller import productos_bp
from src.controllers.categorias_controller import categorias_bp
from src.controllers.factura__controller import facturas_bp
from src.controllers.vendedores_controller import vendedores_bp
from src.controllers.clientes_controller import clientes_bp
from src.controllers.home_controller import index_bp
from flask_controller import FlaskControllerRegister
from src.models import Base, engine

app = Flask (__name__)

app.secret_key = "secret key"
app.register_blueprint(productos_bp)
app.register_blueprint(categorias_bp)
app.register_blueprint(facturas_bp)
app.register_blueprint(vendedores_bp)
app.register_blueprint(clientes_bp)
app.register_blueprint(index_bp)

register_controllers = FlaskControllerRegister(app)
register_controllers.register_package('src.controllers')

Base.metadata.create_all(engine)

if __name__ == '__main__':
    app.run(debug=True)



