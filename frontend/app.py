import streamlit as st

from api_client import list_transactions, get_balance


# ═══════════════════════════════════════════
# Configuration de la page
# ═══════════════════════════════════════════

st.set_page_config(
    page_title="Budget Tracker",
    page_icon="💰",
    layout="wide",
)


# ═══════════════════════════════════════════
# Titre
# ═══════════════════════════════════════════

st.title("💰 Budget Tracker")
st.caption("Suivi de tes revenus et dépenses")


# ═══════════════════════════════════════════
# Récupération des données (appel API)
# ═══════════════════════════════════════════

try:
    balance = get_balance()
    transactions = list_transactions()
except Exception as e:
    st.error(f"Impossible de contacter l'API backend : {e}")
    st.info("Vérifie que le serveur FastAPI tourne sur http://127.0.0.1:8000")
    st.stop()


# ═══════════════════════════════════════════
# Calculs locaux
# ═══════════════════════════════════════════

total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
total_expense = sum(t["amount"] for t in transactions if t["type"] == "expense")


# ═══════════════════════════════════════════
# Affichage des métriques (3 colonnes)
# ═══════════════════════════════════════════

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="💼 Revenus", value=f"{total_income:.2f} €")

with col2:
    st.metric(label="🛒 Dépenses", value=f"{total_expense:.2f} €")

with col3:
    delta_color = "normal" if balance >= 0 else "inverse"
    st.metric(
        label="📊 Solde",
        value=f"{balance:.2f} €",
        delta=f"{balance:.2f} €",
        delta_color=delta_color,
    )


# ═══════════════════════════════════════════
# Message d'accueil
# ═══════════════════════════════════════════

st.divider()

if not transactions:
    st.info("👋 Aucune transaction pour l'instant. Ajoute-en une via le menu à gauche !")
else:
    st.success(f"✅ {len(transactions)} transaction(s) enregistrée(s).")

st.markdown(
    """
    ### 🧭 Navigation
    Utilise le menu de gauche pour :
    - ➕ **Ajouter** une transaction
    - 📜 Voir l'**historique**
    - 📊 Consulter le **dashboard** avec graphiques
    """
)