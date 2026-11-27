from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

DATABASE_URL = "postgresql+psycopg2://my_project_ug01_user:Gt1Y2cu1JSxOlg2uXTjncVKjbNNG9Tzx@dpg-dc36nh9ksfps7396v7ng-a.oregon-postgres.render.com/my_project_ug01"

engine = create_engine(DATABASE_URL)
session_local = sessionmaker(autocommit = False, autoflush= False, bind=engine)
base = declarative_base()


# def get_connection():
#     db = session_local()
#     try:
#         yield db
#     finally:
#         db.close