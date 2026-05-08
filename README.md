# FactureFacile - SaaS de Facturation pour Freelances

Un système de facturation simple et facile à utiliser pour les freelances.

## Fonctionnalités

- ✅ Gestion des clients (ajout, suppression, liste)
- ✅ Création de factures avec plusieurs articles
- ✅ Suivi du statut des factures (brouillon, envoyé, payé)
- ✅ Tableau de bord avec statistiques
- ✅ Calcul automatique des totaux
- ✅ Interface moderne et responsive

## Installation

### Backend (Flask)

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
pip install flask flask-cors flask-sqlalchemy
python app.py
```

Le serveur backend démarre sur http://localhost:5000

### Frontend

Ouvrez simplement le fichier `frontend/index.html` dans votre navigateur, ou servez-le avec un serveur HTTP:

```bash
cd frontend
python3 -m http.server 8080
```

Puis ouvrez http://localhost:8080 dans votre navigateur.

## Utilisation

1. **Ajouter un client**: Allez dans l'onglet "Clients" et remplissez le formulaire
2. **Créer une facture**: Cliquez sur "+ Nouvelle Facture", sélectionnez un client, ajoutez des articles
3. **Suivre les paiements**: Changez le statut des factures (brouillon → envoyé → payé)
4. **Voir les statistiques**: Le tableau de bord affiche le total des factures, montants payés et en attente

## Architecture

- **Backend**: Flask (Python) avec SQLite comme base de données
- **Frontend**: HTML/CSS/JavaScript pur (aucun framework nécessaire)
- **API REST**: Communication entre frontend et backend via JSON

## Structure des fichiers

```
/workspace
├── backend/
│   ├── app.py              # Application Flask
│   └── venv/               # Environnement virtuel Python
└── frontend/
    └── index.html          # Interface utilisateur
```

## API Endpoints

### Clients
- `GET /api/clients` - Liste tous les clients
- `POST /api/clients` - Crée un nouveau client
- `DELETE /api/clients/<id>` - Supprime un client

### Factures
- `GET /api/invoices` - Liste toutes les factures
- `POST /api/invoices` - Crée une nouvelle facture
- `PUT /api/invoices/<id>` - Met à jour une facture
- `PUT /api/invoices/<id>/status` - Change le statut d'une facture
- `DELETE /api/invoices/<id>` - Supprime une facture

## Licence

MIT License - Usage libre pour les freelances