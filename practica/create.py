from sqlalchemy import Column, String, Integer
from setup import Base, session
from models import Property


#1.- CREATE
# Crear los modelos
class Property(Base):
    __tablename__ = "properties"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    address = Column(String)

#Agregar múltiples propiedades
list_properties = [
    Property(name='A due passi'),
    Property(name='At plaza'),
    Property(name='On the rocks'),
    Property(name='Limelight villa'),
    Property(name='Shore thing')
]
session.add_all(list_properties)
session.commit()

# Manejo de errores
try: 
    new_property = Property(name=None)
    session.add(new_property)
    session.commit()
except Exception as e:
    print('No se ha podido añadir la pripiedad', e)