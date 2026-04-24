from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.schemas.transaction import TransactionCreate, TransactionResponse
from backend.services import transaction_service


router = APIRouter(prefix="/transactions", tags=["Transactions"])


# ═══════════════════════════════════════════
# POST /transactions → créer une transaction
# ═══════════════════════════════════════════

@router.post("/", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_transaction(
    data: TransactionCreate,
    db: Session = Depends(get_db),
):
    return transaction_service.create_transaction(db, data)


# ═══════════════════════════════════════════
# GET /transactions → lister (avec filtres)
# ═══════════════════════════════════════════

@router.get("/", response_model=list[TransactionResponse])
def list_transactions(
    year: Optional[int] = None,
    month: Optional[int] = None,
    db: Session = Depends(get_db),
):
    return transaction_service.get_transactions(db, year=year, month=month)


# ═══════════════════════════════════════════
# DELETE /transactions/{id}
# ═══════════════════════════════════════════

@router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db),
):
    deleted = transaction_service.delete_transaction(db, transaction_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Transaction {transaction_id} not found",
        )
    return None


# ═══════════════════════════════════════════
# GET /transactions/balance → solde courant
# ═══════════════════════════════════════════

@router.get("/balance")
def get_balance(db: Session = Depends(get_db)):
    return {"balance": transaction_service.get_balance(db)}


# ═══════════════════════════════════════════
# GET /transactions/stats/by-category → pour camembert
# ═══════════════════════════════════════════

@router.get("/stats/by-category")
def get_expenses_by_category(db: Session = Depends(get_db)):
    return transaction_service.get_expenses_by_category(db)