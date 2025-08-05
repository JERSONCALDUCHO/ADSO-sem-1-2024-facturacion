from flask import Blueprint, render_template
from flask_controller import FlaskController

index_bp = Blueprint('index_bp', __name__)
class HomeController(FlaskController):
    @index_bp.route('/')
    def index():
       return render_template('index.html',titulo='Bienvenido a la aplicación de facturación')