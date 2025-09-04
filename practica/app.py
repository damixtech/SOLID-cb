from setup import engine, Base
from models import Property
from sqlalchemy.orm import sessionmaker

#Configuración de la sesión
if __name__ == '__main__': 
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(autoflush=False, bind=engine)
    # db = SessionLocal()
    # new_property = Property(id=1, name='Al Alba')
    # db.add(new_property)
    # db.commit()