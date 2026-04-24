import pandas as pd
import plotly.express as px
import streamlit as st

from api_client import get_expenses_by_category


st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

st.title("📊 Dashboard")
st.caption("Vue d'ensemble de tes dépenses")


# ═══════════════════════════════════════════
# Récupération des données
# ═══════════════════════════════════════════

try:
    expenses = get_expenses_by_category()
except Exception as e:
    st.error(f"Impossible de contacter l'API : {e}")
    st.stop()

if not expenses:
    st.info("Aucune dépense enregistrée. Ajoute-en via la page 'Ajouter' !")
    st.stop()


# ═══════════════════════════════════════════
# Graphique camembert
# ═══════════════════════════════════════════

categories = list(expenses.keys())
amounts = list(expenses.values())

fig = px.pie(
    values=amounts,
    names=categories,
    title="Répartition des dépenses par catégorie",
    hole=0.3,  # donut chart
)

fig.update_traces(textposition="inside", textinfo="percent+label")

st.plotly_chart(fig, use_container_width=True)


# ═══════════════════════════════════════════
# Tableau récap + total
# ═══════════════════════════════════════════

st.divider()
st.subheader("💡 Détail par catégorie")

df = pd.DataFrame(
    {"Catégorie": categories, "Montant (€)": amounts}
).sort_values("Montant (€)", ascending=False)

col1, col2 = st.columns([2, 1])

with col1:
    st.dataframe(df, use_container_width=True, hide_index=True)

with col2:
    total = sum(amounts)
    st.metric("💸 Total dépenses", f"{total:.2f} €")