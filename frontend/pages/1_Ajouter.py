from datetime import date

import streamlit as st

from api_client import create_transaction


st.set_page_config(page_title="Ajouter", page_icon="➕")

st.title("➕ Ajouter une transaction")


# ═══════════════════════════════════════════
# Listes de choix (doivent matcher les Enums backend)
# ═══════════════════════════════════════════

TYPES = ["expense", "income"]
CATEGORIES = ["food", "transport", "leisure", "housing", "health", "other"]


# ═══════════════════════════════════════════
# Formulaire
# ═══════════════════════════════════════════

with st.form("add_transaction_form", clear_on_submit=True):
    amount = st.number_input("Montant (€)", min_value=0.01, step=1.0, format="%.2f")
    type_ = st.selectbox("Type", TYPES)
    category = st.selectbox("Catégorie", CATEGORIES)
    description = st.text_input("Description (optionnel)")
    tx_date = st.date_input("Date", value=date.today())

    submit = st.form_submit_button("✅ Ajouter")


# ═══════════════════════════════════════════
# Traitement du submit
# ═══════════════════════════════════════════

if submit:
    data = {
        "amount": amount,
        "type": type_,
        "category": category,
        "description": description if description else None,
        "date": tx_date.isoformat(),
    }

    try:
        result = create_transaction(data)
        st.success(f"✅ Transaction #{result['id']} ajoutée avec succès !")
        st.json(result)
    except Exception as e:
        st.error(f"❌ Erreur lors de l'ajout : {e}")