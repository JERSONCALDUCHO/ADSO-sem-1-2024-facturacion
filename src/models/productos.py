from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship
from src.models import session, Base
from src.models.categorias import Categorias

class Productos(Base):
    __tablename__ = "productos"
    id = Column (Integer, primary_key=True)
    codigo = Column (String(9), unique=True, nullable=False)
    descripcion = Column (String(300), unique=True, nullable=False)
    cantidad_inventario = Column (Float(10,8), nullable=False)
    precio_unitario = Column (Float(10,8), nullable=False)
    unidad_medida = Column (String(3), nullable=False)
    id_categoria = Column (Integer, ForeignKey('categorias.id'),nullable=False)
    categoria = relationship("Categorias", back_populates="productos_rel")

    def __init__(self,codigo,descripcion,cantidad_inventario,precio_unitario,unidad_medida,id_categoria):
        self.codigo = codigo
        self.descripcion = descripcion
        self.cantidad_inventario = cantidad_inventario
        self.precio_unitario = precio_unitario
        self.unidad_medida = unidad_medida
        self.id_categoria = id_categoria

    def crear_producto(producto):
        try:
            producto = session.add(producto)
            session.commit()
        except:
            session.rollback()
        return producto

    def traer_productos():
        productos = session.query(Productos).all()
        return productos
    
    def traer_producto_por_codigo(codigo):
        producto = session.query(Productos).filter(Productos.codigo == codigo).first()
        return producto 
    
    def traer_producto_por_descripcion(descripcion):
        producto = session.query(Productos).filter(Productos.descripcion == descripcion).first()
        return producto
    
    def eliminar_producto(id):
        producto = session.query(Productos).filter(Productos.id == id).first()
        session.delete(producto)
        session.commit()
        return producto

    def editar_producto(id):
        producto = session.query(Productos).filter(Productos.id == id).first()
        session.commit()
        return producto 
    
    def as_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
    
    def obtener_producto_por_descripcion(descripcion):
        producto = session.query(Productos).filter(Productos.descripcion == descripcion).first()
        return producto.as_dict()