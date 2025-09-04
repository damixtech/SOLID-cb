from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv
load_dotenv()

#Url y password de la base de datos
DDBB_PASSWORD = os.getenv('DB_PASSWORD')
URL_DATABASE = f'mysql+pymysql://root:{DDBB_PASSWORD}@localhost:3306/bluebay-test'


#Crear motor de la base de datos
engine = create_engine(URL_DATABASE, echo=True)

#Clase Base para definir los modelos
Base = declarative_base()


#Configuración de inicio de sesión 
Session = sessionmaker(bind=engine)

#Iniciar la sesión
session = Session()