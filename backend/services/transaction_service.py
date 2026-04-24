from datetime import date
from typing import Optional

from sqlalchemy.orm import Session
from sqlalchemy import extract, func

from backend.models.transaction import Transaction, TransactionType, Category
from backend.schemas.transaction import TransactionCreate


# ═══════════════════════════════════════════
# CREATE
# ═══════════════════════════════════════════

def create_transaction(db: Session, data: TransactionCreate) -> Transaction:
    """Crée une nouvelle transaction en DB."""
    transaction = Transaction(
        amount=data.amount,
        type=data.type,
        category=data.category,
        description=data.description,
        date=data.date or date.today(),
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)  # recharge l'objet avec l'id généré
    return transaction


# ═══════════════════════════════════════════
# READ
# ═══════════════════════════════════════════

def get_transactions(
    db: Session,
    year: Optional[int] = None,
    month: Optional[int] = None,
) -> list[Transaction]:
    """Liste toutes les transactions, avec filtre optionnel par année/mois."""
    query = db.query(Transaction)
    if year is not None:
        query = query.filter(extract("year", Transaction.date) == year)
    if month is not None:
        query = query.filter(extract("month", Transaction.date) == month)
    return query.order_by(Transaction.date.desc()).all()


# ═══════════════════════════════════════════
# DELETE
# ═══════════════════════════════════════════

def delete_transaction(db: Session, transaction_id: int) -> bool:
    """Supprime une transaction par son id. Retourne True si supprimée, False si introuvable."""
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if transaction is None:
        return False
    db.delete(transaction)
    db.commit()
    return True


# ═══════════════════════════════════════════
# AGRÉGATIONS
# ═══════════════════════════════════════════

def get_balance(db: Session) -> float:
    """Calcule le solde courant : somme des revenus - somme des dépenses."""
    income = db.query(func.coalesce(func.sum(Transaction.amount), 0)).filter(
        Transaction.type == TransactionType.INCOME
    ).scalar()
    expense = db.query(func.coalesce(func.sum(Transaction.amount), 0)).filter(
        Transaction.type == TransactionType.EXPENSE
    ).scalar()
    return float(income) - float(expense)


def get_expenses_by_category(db: Session) -> dict[str, float]:
    """Retourne la somme des dépenses par catégorie (pour le graphique camembert)."""
    results = (
        db.query(Transaction.category, func.sum(Transaction.amount))
        .filter(Transaction.type == TransactionType.EXPENSE)
        .group_by(Transaction.category)
        .all()
    )
    return {category.value: float(total) for category, total in results}