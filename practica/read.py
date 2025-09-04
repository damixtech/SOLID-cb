from setup import session
from models import Property

#2.- READ
#Consultar los datos - READ

#Devuelve un objeto con muchas instancias (first se queda la primera)
created_properties = session.query(Property).filter_by(name='Al Alba').first() 
print(created_properties.name) #Imprime el nombre de la fila 1


all_properties = session.query(Property).all()
for property in all_properties:
    print(property.id, property.name)

#Filtrar datos
index10 = session.query(Property).filter(Property.id > 10).all()
for property in index10:
    print(property.id, property.name)

#Filtrar datos por varios parámetros
shorething = session.query(Property).filter(Property.name=='Shore thing', Property.id >= 10).all()
for propiedad in shorething:
    print(propiedad.id, propiedad.name)

#Contar los registros
num_properties = session.query(Property).count()
print('Numero de propiedades:', num_properties)