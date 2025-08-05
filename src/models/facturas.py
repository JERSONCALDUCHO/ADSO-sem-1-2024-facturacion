from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from src.models import session, Base
from sqlalchemy.orm import sessionmaker, relationship

class Facturas(Base):
    __tablename__= "facturas"
    id = Column(Integer, primary_key=True)
    fecha_hora = Column(DateTime, nullable=False)
    fact_nombres_cliente = Column (String(300), nullable=False)
    fact_apellidos_cliente = Column (String(300), nullable=False)
    fact_numero_cliente = Column (String(15), nullable=False)
    fact_email_cliente = Column (String(100), nullable=False)
    fact_num_documento_cliente = Column (String(15), nullable=False)
    fact_nombres_vendedor = Column (String(300), nullable=False)
    fact_apellidos_vendedor = Column (String(300), nullable=False)
    fact_numero_vendedor = Column (String(15), nullable=False)
    fact_email_vendedor = Column (String(100), nullable=False)
    fact_num_documento_vendedor = Column (String(15), nullable=False)
    fact_producto = Column (String(300), nullable=False)
    fact_producto_precio = Column (Float(10,8))
    cantidad_producto = Column(Float(10,8), nullable=False)
    total = Column(Float(10,8))

    def __init__(self, 
                 fecha_hora,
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
                 total):
        self.fecha_hora = fecha_hora
        self.fact_nombres_cliente = fact_nombres_cliente
        self.fact_apellidos_cliente = fact_apellidos_cliente
        self.fact_numero_cliente = fact_numero_cliente
        self.fact_email_cliente = fact_email_cliente
        self.fact_num_documento_cliente = fact_num_documento_cliente
        self.fact_nombres_vendedor = fact_nombres_vendedor
        self.fact_apellidos_vendedor = fact_apellidos_vendedor
        self.fact_numero_vendedor = fact_numero_vendedor
        self.fact_email_vendedor = fact_email_vendedor
        self.fact_num_documento_vendedor = fact_num_documento_vendedor
        self.fact_producto = fact_producto
        self.fact_producto_precio = fact_producto_precio
        self.cantidad_producto = cantidad_producto
        self.total = total

    def crear_factura(factura):
        factura = session.add(factura)
        session.commit()
        return factura
    
    def traer_facturas():
        facturas = session.query(Facturas).all()
        return facturas
    
    def eliminar_factura(id):
        factura = session.query(Facturas).filter(Facturas.id == id).first()
        session.delete(factura)
        session.commit()
        return factura