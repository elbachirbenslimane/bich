# Solution d'Identification de la Composition d'un Repas et Calcul des Calories

## 🍽️ Description

Cette solution Python permet d'identifier la composition d'un repas et de calculer les calories ainsi que les macronutriments (protéines, glucides, lipides) qui le composent.

## ✨ Fonctionnalités

- **Base de données intégrée** : 33 aliments courants classés par catégories (fruits, légumes, protéines, produits laitiers, céréales, matières grasses, snacks)
- **Calcul précis des calories** : Basé sur les quantités en grammes pour chaque aliment
- **Analyse nutritionnelle complète** : 
  - Total des calories
  - Répartition des macronutriments (protéines, glucides, lipides)
  - Pourcentages énergétiques
  - Recommandations personnalisées
- **Interface utilisateur intuitive** : Menu interactif en ligne de commande
- **Mode programmatique** : Utilisation via API Python pour intégration dans d'autres projets

## 🚀 Installation

Aucune dépendance externe n'est requise. Le script utilise uniquement la bibliothèque standard Python.

```bash
cd /workspace
```

## 💡 Utilisation

### Mode Interactif

```bash
python3 calorie_calculator.py
```

### Mode Démonstration

```bash
python3 calorie_calculator.py --exemple
```

### Mode Programmatique

```python
from calorie_calculator import Repas

dejeuner = Repas("Déjeuner équilibré")
dejeuner.ajouter_composant("poulet", 150)
dejeuner.ajouter_composant("riz", 200)
dejeuner.afficher_composition()
dejeuner.analyser()
```

## 🥗 Aliments Disponibles

**Fruits**: Pomme, Banane, Orange, Raisin, Fraise  
**Légumes**: Carotte, Brocoli, Épinard, Tomate, Concombre, Pomme de terre, Riz, Pâtes  
**Protéines**: Poulet, Boeuf, Poisson, Saumon, Oeuf, Jambon  
**Produits laitiers**: Lait, Yaourt, Fromage  
**Céréales**: Pain blanc, Pain complet, Céréales  
**Matières grasses**: Beurre, Huile d'olive, Huile de tournesol  
**Snacks**: Chocolat, Gâteau, Glace, Noix, Amandes

## 📄 Licence

Libre utilisation à titre éducatif.
