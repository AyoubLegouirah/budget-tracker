from datetime import date
from enum import Enum

from sqlalchemy import Column, Integer, Float, String, Date
from sqlalchemy import Enum as SQLEnum

from backend.database import Base


# ═══════════════════════════════════════════
# ENUMS : listes fermées de valeurs autorisées
# ═══════════════════════════════════════════

class TransactionType(str, Enum):
    INCOME = "income"
    EXPENSE = "expense"


class Category(str, Enum):
    FOOD = "food"
    TRANSPORT = "transport"
    LEISURE = "leisure"
    HOUSING = "housing"
    HEALTH = "health"
    OTHER = "other"


# ═══════════════════════════════════════════
# MODÈLE SQLALCHEMY : la table "transactions"
# ═══════════════════════════════════════════

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    type = Column(SQLEnum(TransactionType), nullable=False)
    category = Column(SQLEnum(Category), nullable=False)
    description = Column(String, nullable=True)
    date = Column(Date, nullable=False, default=date.today)