from fastapi import FastAPI

from backend.database import Base, engine
from backend.models import transaction  # noqa: F401
from backend.routes import transactions


Base.metadata.create_all(bind=engine)


app = FastAPI(title="Budget Tracker API")
app.include_router(transactions.router)


@app.get("/")
def root():
    return {"message": "Budget Tracker API is running 🚀"}