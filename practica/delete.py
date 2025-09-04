from setup import session
from models import Property


#4. DELETE
#Eliminar un registro

property_to_delete = session.query(Property).filter_by(name='At plaza').all()

if property_to_delete:
    for property in property_to_delete:
        session.delete(property)
        session.commit() #Hacer comit siempre después de hacer un cambio