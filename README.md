# 💰 Budget Tracker

Application full-stack de suivi de revenus et dépenses personnels, construite avec **FastAPI**, **Streamlit** et **SQLite**.

Projet d'apprentissage Python axé sur les bonnes pratiques : architecture en couches, typage strict, validation de données, séparation backend/frontend.

---

## 🧩 Fonctionnalités (MVP)

- ➕ Ajouter une transaction (revenu ou dépense)
- 🗑️ Supprimer une transaction
- 📜 Consulter l'historique avec filtres année/mois
- 💰 Visualiser le solde courant (revenus - dépenses)
- 📊 Graphique camembert de la répartition des dépenses par catégorie

---

## 🏗️ Architecture

```
budget-tracker/
│
├── backend/                     # API FastAPI
│   ├── main.py                  # Entry point FastAPI + inclusion des routes
│   ├── config.py                # Settings Pydantic (lecture .env)
│   ├── database.py              # Engine + Session SQLAlchemy + get_db
│   │
│   ├── models/                  # Structure DB (SQLAlchemy)
│   │   └── transaction.py
│   ├── schemas/                 # Validation API (Pydantic DTOs)
│   │   └── transaction.py
│   ├── services/                # Logique métier
│   │   └── transaction_service.py
│   └── routes/                  # Endpoints HTTP
│       └── transactions.py
│
├── frontend/                    # UI Streamlit
│   ├── app.py                   # Page d'accueil (solde)
│   ├── api_client.py            # Client HTTP centralisé
│   └── pages/
│       ├── 1_Ajouter.py
│       ├── 2_Historique.py
│       └── 3_Dashboard.py
│
├── .env                         # Variables d'env (non commit)
├── .env.example                 # Template des variables
├── requirements.txt
└── README.md
```

### Séparation en couches (backend)

| Couche       | Rôle                                                  |
|--------------|-------------------------------------------------------|
| **routes**   | Réception des requêtes HTTP, codes de statut         |
| **schemas**  | Validation entrée/sortie (Pydantic)                   |
| **services** | Logique métier (calculs, règles)                      |
| **models**   | Mapping ORM vers la table SQL (SQLAlchemy)            |

### Flux d'une requête

```
Streamlit (UI)
   ↓ requests.post(...)
api_client.py
   ↓ HTTP
FastAPI routes → schema (validation) → service → model → SQLite
   ↓ response_model (serialization)
   ↓ JSON
Streamlit affiche
```

---

## 🛠️ Stack technique

| Composant         | Techno                  |
|-------------------|-------------------------|
| Backend framework | FastAPI                 |
| Serveur ASGI      | Uvicorn                 |
| ORM               | SQLAlchemy              |
| Validation        | Pydantic v2             |
| Base de données   | SQLite                  |
| Frontend          | Streamlit (multi-pages) |
| Graphiques        | Plotly                  |
| Data manipulation | Pandas                  |
| Client HTTP       | Requests                |

---

## 🚀 Lancer le projet localement

### Prérequis

- Python 3.11+
- Git

### 1. Cloner le dépôt

```bash
git clone https://github.com/LEGOUIRAH-Ayoub/budget-tracker.git
cd budget-tracker
```

### 2. Créer et activer l'environnement virtuel

**Windows (PowerShell) :**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux :**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer les variables d'environnement

```bash
cp .env.example .env
```

Le fichier `.env` contient par défaut :
```
DATABASE_URL=sqlite:///./budget.db
```

### 5. Lancer le backend

Dans un **premier terminal** (avec le venv activé) :
```bash
uvicorn backend.main:app --reload
```

API disponible sur : **http://127.0.0.1:8000**
Doc interactive Swagger : **http://127.0.0.1:8000/docs**

### 6. Lancer le frontend

Dans un **second terminal** (avec le venv activé) :
```bash
streamlit run frontend/app.py
```

UI disponible sur : **http://localhost:8501**

---

## 📡 Endpoints API

| Méthode | Route                                 | Description                          |
|---------|---------------------------------------|--------------------------------------|
| `POST`  | `/transactions/`                      | Créer une transaction                |
| `GET`   | `/transactions/`                      | Lister (filtres `?year=&month=`)     |
| `DELETE`| `/transactions/{id}`                  | Supprimer par id                     |
| `GET`   | `/transactions/balance`               | Solde courant (revenus - dépenses)   |
| `GET`   | `/transactions/stats/by-category`     | Dépenses par catégorie (camembert)   |

### Exemple de requête

```bash
curl -X POST http://127.0.0.1:8000/transactions/ \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 50,
    "type": "expense",
    "category": "food",
    "description": "McDonalds"
  }'
```

---

## 📐 Modèle de données

### Table `transactions`

| Champ         | Type                 | Contraintes               |
|---------------|----------------------|---------------------------|
| `id`          | Integer              | Primary key, auto-incr    |
| `amount`      | Float                | > 0, obligatoire          |
| `type`        | Enum                 | `income` \| `expense`     |
| `category`    | Enum                 | 6 catégories prédéfinies  |
| `description` | String               | Optionnel                 |
| `date`        | Date                 | Défaut = aujourd'hui      |

### Catégories disponibles

`food`, `transport`, `leisure`, `housing`, `health`, `other`

---

## 🧠 Concepts Python mis en pratique

- Architecture en couches (routes / services / models / schemas)
- Environnement virtuel (`venv`) et gestion de dépendances
- Variables d'environnement typées (`pydantic-settings`)
- ORM : mapping objet ↔ table via SQLAlchemy
- Validation de données avec Pydantic (entrée/sortie API)
- Dependency Injection (`Depends(...)` FastAPI)
- `yield` et context managers pour la gestion de session DB
- Enums fermés pour la cohérence des données
- Paradigme re-run de Streamlit et `st.form`
- Centralisation du client HTTP (pattern service)

---

## 🔮 Améliorations possibles (v2)

- [ ] Édition d'une transaction (endpoint `PATCH`)
- [ ] Budget prévisionnel par catégorie avec alertes
- [ ] Export CSV de l'historique
- [ ] Tests unitaires avec `pytest`
- [ ] Migrations de schéma avec Alembic
- [ ] Authentification JWT (multi-utilisateurs)
- [ ] Dockerisation (Dockerfile + docker-compose)
- [ ] Déploiement (Render / Fly.io)

---

## 👤 Auteur

**Ayoub Legouirah** — Full Stack Developer
- GitHub : [@LEGOUIRAH-Ayoub](https://github.com/LEGOUIRAH-Ayoub)

---

## 📝 Licence

Projet personnel à but pédagogique.