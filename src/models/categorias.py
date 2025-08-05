from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import sessionmaker, relationship
from src.models import session, Base

class Categorias(Base):
    __tablename__ = "categorias"
    id = Column(Integer, primary_key=True)
    nombre_categoria = Column(String(300), unique=True, nullable=False)
    productos_rel = relationship("Productos", back_populates="categoria", cascade="all, delete-orphan")

    def __init__(self, nombre_categoria):
        self.nombre_categoria = nombre_categoria

    def crear_categoria(categoria):
        categoria = session.add(categoria)
        session.commit()
        return categoria

    def traer_categorias():
        categorias = session.query(Categorias).all()
        return categorias
    
    def traer_categoria_por_nombre(nombre_categoria):
        categoria = session.query(Categorias).filter(Categorias.nombre_categoria == nombre_categoria).first()
        return categoria
    
    def eliminar_categoria(id):
        categoria = session.query(Categorias).filter(Categorias.id == id).first()
        session.delete(categoria)
        session.commit()
        return categoria
    
    def editar_categoria(id):
        categoria = session.query(Categorias).filter(Categorias.id == id).first()
        session.commit()
        return categoria