from datetime import date

import pandas as pd
import streamlit as st

from api_client import list_transactions, delete_transaction


st.set_page_config(page_title="Historique", page_icon="📜", layout="wide")

st.title("📜 Historique des transactions")


# ═══════════════════════════════════════════
# Filtres dans la sidebar
# ═══════════════════════════════════════════

MONTHS = {
    "Tous": None,
    "Janvier": 1, "Février": 2, "Mars": 3, "Avril": 4,
    "Mai": 5, "Juin": 6, "Juillet": 7, "Août": 8,
    "Septembre": 9, "Octobre": 10, "Novembre": 11, "Décembre": 12,
}

current_year = date.today().year
YEARS = ["Toutes"] + list(range(current_year, current_year - 5, -1))

with st.sidebar:
    st.subheader("🔍 Filtres")
    selected_year_label = st.selectbox("Année", YEARS)
    selected_month_label = st.selectbox("Mois", list(MONTHS.keys()))

year = None if selected_year_label == "Toutes" else selected_year_label
month = MONTHS[selected_month_label]


# ═══════════════════════════════════════════
# Récupération des transactions
# ═══════════════════════════════════════════

try:
    transactions = list_transactions(year=year, month=month)
except Exception as e:
    st.error(f"Impossible de contacter l'API : {e}")
    st.stop()


# ═══════════════════════════════════════════
# Affichage
# ═══════════════════════════════════════════

if not transactions:
    st.info("Aucune transaction pour cette période.")
    st.stop()


# Tableau principal
df = pd.DataFrame(transactions)
df = df[["id", "date", "type", "category", "amount", "description"]]
st.dataframe(df, use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════
# Suppression
# ═══════════════════════════════════════════

st.divider()
st.subheader("🗑️ Supprimer une transaction")

ids = [t["id"] for t in transactions]
id_to_delete = st.selectbox("ID à supprimer", ids)

if st.button("❌ Supprimer", type="primary"):
    try:
        delete_transaction(id_to_delete)
        st.success(f"✅ Transaction #{id_to_delete} supprimée.")
        st.rerun()
    except Exception as e:
        st.error(f"❌ Erreur : {e}")