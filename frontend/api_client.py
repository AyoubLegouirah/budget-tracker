from typing import Optional

import requests


BASE_URL = "http://127.0.0.1:8000"


# ═══════════════════════════════════════════
# TRANSACTIONS
# ═══════════════════════════════════════════

def create_transaction(data: dict) -> dict:
    """Crée une transaction."""
    response = requests.post(f"{BASE_URL}/transactions/", json=data)
    if not response.ok:
        # Afficher le détail de l'erreur du serveur
        raise Exception(f"{response.status_code} - {response.text}")
    return response.json()

def list_transactions(year: Optional[int] = None, month: Optional[int] = None) -> list[dict]:
    """Liste les transactions, avec filtres optionnels."""
    params = {}
    if year is not None:
        params["year"] = year
    if month is not None:
        params["month"] = month
    response = requests.get(f"{BASE_URL}/transactions/", params=params)
    response.raise_for_status()
    return response.json()


def delete_transaction(transaction_id: int) -> None:
    """Supprime une transaction par id."""
    response = requests.delete(f"{BASE_URL}/transactions/{transaction_id}")
    response.raise_for_status()


# ═══════════════════════════════════════════
# AGRÉGATIONS
# ═══════════════════════════════════════════

def get_balance() -> float:
    """Récupère le solde courant."""
    response = requests.get(f"{BASE_URL}/transactions/balance")
    response.raise_for_status()
    return response.json()["balance"]


def get_expenses_by_category() -> dict[str, float]:
    """Récupère la somme des dépenses par catégorie (pour graphique)."""
    response = requests.get(f"{BASE_URL}/transactions/stats/by-category")
    response.raise_for_status()
    return response.json()