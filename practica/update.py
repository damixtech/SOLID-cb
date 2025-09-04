from setup import session
from models import Property


# 3.- UPDATE
#Modificar registros
property_to_update = session.query(Property).filter(Property.name =='Shore thing').all()

if property_to_update: #Si encuentra algo con la query anterior
    for property in property_to_update:
        property.name = 'Malaga suites'
        session.commit() #Hacer comit siempre después de hacer un cambio