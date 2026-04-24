from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from backend.config import settings


# 1. L'ENGINE : le "tuyau" qui parle à SQLite
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False},  # spécifique SQLite, voir explication
)

# 2. SESSION FACTORY : une "usine" qui fabrique des sessions à la demande
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 3. BASE : classe parent dont hériteront tous nos modèles (tables)
Base = declarative_base()


# 4. DEPENDENCY : fonction qui fournit une session à FastAPI puis la ferme
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()