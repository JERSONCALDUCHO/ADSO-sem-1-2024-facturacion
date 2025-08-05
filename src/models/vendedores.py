from sqlalchemy import Column, Integer, String, Date
from src.models import session, Base
from sqlalchemy.orm import sessionmaker, relationship

class Vendedores(Base):
    __tablename__ = "vendedores"
    id = Column (Integer, primary_key=True)
    nombres_vendedor = Column (String(300), nullable=False)
    apellidos_vendedor = Column (String(300), nullable=False)
    numero_vendedor = Column (String(15), nullable=False)
    email_vendedor = Column (String(100), nullable=False)
    tipo_documento_vendedor = Column (String(30), nullable=False)
    num_documento_vendedor = Column (String(15), nullable=False)
    nacimiento_vendedor = Column (Date, nullable=False)

    def __init__(self, nombres_vendedor, apellidos_vendedor, numero_vendedor, email_vendedor, tipo_documento_vendedor, num_documento_vendedor, nacimiento_vendedor):
        self.nombres_vendedor = nombres_vendedor
        self.apellidos_vendedor = apellidos_vendedor
        self.numero_vendedor = numero_vendedor
        self.email_vendedor = email_vendedor
        self.tipo_documento_vendedor = tipo_documento_vendedor
        self.num_documento_vendedor = num_documento_vendedor
        self.nacimiento_vendedor = nacimiento_vendedor

    def crear_vendedor(vendedor):
        vendedor = session.add(vendedor)
        session.commit()
        return vendedor
    
    def traer_vendedores():
        vendedores = session.query(Vendedores).all()
        return vendedores
    
    def as_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
    
    def obtener_vendedor_por_documento_identidad(num_documento_vendedor):
        vendedor = session.query(Vendedores).filter(Vendedores.num_documento_vendedor == num_documento_vendedor).first()
        print(vendedor)
        return vendedor.as_dict()
    
    def eliminar_vendedor(id):
        vendedor = session.query(Vendedores).filter(Vendedores.id == id).first()
        session.delete(vendedor)
        session.commit()
        return vendedor
    
    def editar_vendedor(id):
        vendedor = session.query(Vendedores).filter(Vendedores.id == id).first()
        session.commit()
        return vendedor
