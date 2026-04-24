#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Solution d'identification de la composition d'un repas et de calcul des calories
"""

class Aliment:
    """Représente un aliment avec ses informations nutritionnelles."""
    
    def __init__(self, nom, calories_par_100g, proteines=0, glucides=0, lipides=0):
        self.nom = nom
        self.calories_par_100g = calories_par_100g
        self.proteines = proteines  # en grammes pour 100g
        self.glucides = glucides    # en grammes pour 100g
        self.lipides = lipides      # en grammes pour 100g
    
    def get_calories(self, grammes):
        """Calcule les calories pour une quantité donnée."""
        return (self.calories_par_100g * grammes) / 100
    
    def get_nutriments(self, grammes):
        """Calcule les nutriments pour une quantité donnée."""
        facteur = grammes / 100
        return {
            'calories': self.get_calories(grammes),
            'proteines': self.proteines * facteur,
            'glucides': self.glucides * facteur,
            'lipides': self.lipides * facteur
        }
    
    def __str__(self):
        return f"{self.nom} ({self.calories_par_100g} kcal/100g)"


class BaseDeDonneesAliments:
    """Base de données d'aliments courants."""
    
    def __init__(self):
        self.aliments = {}
        self._charger_aliments()
    
    def _charger_aliments(self):
        """Charge les aliments courants dans la base de données."""
        
        # Fruits
        self.ajouter_aliment("pomme", Aliment("Pomme", 52, 0.3, 14, 0.2))
        self.ajouter_aliment("banane", Aliment("Banane", 89, 1.1, 23, 0.3))
        self.ajouter_aliment("orange", Aliment("Orange", 47, 0.9, 12, 0.1))
        self.ajouter_aliment("raisin", Aliment("Raisin", 67, 0.6, 17, 0.4))
        self.ajouter_aliment("fraise", Aliment("Fraise", 32, 0.7, 7.7, 0.3))
        
        # Légumes
        self.ajouter_aliment("carotte", Aliment("Carotte", 41, 0.9, 10, 0.2))
        self.ajouter_aliment("brocoli", Aliment("Brocoli", 34, 2.8, 7, 0.4))
        self.ajouter_aliment("epinard", Aliment("Épinard", 23, 2.9, 3.6, 0.4))
        self.ajouter_aliment("tomate", Aliment("Tomate", 18, 0.9, 3.9, 0.2))
        self.ajouter_aliment("concombre", Aliment("Concombre", 16, 0.7, 3.6, 0.1))
        self.ajouter_aliment("pommedeterre", Aliment("Pomme de terre", 77, 2, 17, 0.1))
        self.ajouter_aliment("riz", Aliment("Riz cuit", 130, 2.7, 28, 0.3))
        self.ajouter_aliment("pates", Aliment("Pâtes cuites", 131, 5, 25, 1.1))
        
        # Protéines
        self.ajouter_aliment("poulet", Aliment("Blanc de poulet", 165, 31, 0, 3.6))
        self.ajouter_aliment("boeuf", Aliment("Boeuf maigre", 250, 26, 0, 15))
        self.ajouter_aliment("poisson", Aliment("Poisson blanc", 100, 20, 0, 2))
        self.ajouter_aliment("saumon", Aliment("Saumon", 208, 20, 0, 13))
        self.ajouter_aliment("oeuf", Aliment("Oeuf", 155, 13, 1.1, 11))
        self.ajouter_aliment("jambon", Aliment("Jambon", 145, 21, 0, 6))
        
        # Produits laitiers
        self.ajouter_aliment("lait", Aliment("Lait entier", 61, 3.2, 4.8, 3.3))
        self.ajouter_aliment("yaourt", Aliment("Yaourt nature", 59, 10, 3.6, 0.4))
        self.ajouter_aliment("fromage", Aliment("Fromage à pâte dure", 402, 25, 1.3, 33))
        
        # Céréales et pains
        self.ajouter_aliment("pain", Aliment("Pain blanc", 265, 9, 49, 3.2))
        self.ajouter_aliment("paincomplet", Aliment("Pain complet", 247, 13, 41, 3.4))
        self.ajouter_aliment("cereales", Aliment("Céréales petit-déjeuner", 380, 8, 75, 5))
        
        # Matières grasses
        self.ajouter_aliment("beurre", Aliment("Beurre", 717, 0.9, 0.1, 81))
        self.ajouter_aliment("huileolive", Aliment("Huile d'olive", 884, 0, 0, 100))
        self.ajouter_aliment("huiletournesol", Aliment("Huile de tournesol", 884, 0, 0, 100))
        
        # Snacks et desserts
        self.ajouter_aliment("chocolat", Aliment("Chocolat au lait", 535, 7.6, 59, 30))
        self.ajouter_aliment("gateau", Aliment("Gâteau", 350, 5, 50, 15))
        self.ajouter_aliment("glace", Aliment("Glace vanille", 207, 3.5, 24, 11))
        self.ajouter_aliment("noix", Aliment("Noix", 654, 15, 14, 65))
        self.ajouter_aliment("amandes", Aliment("Amandes", 579, 21, 22, 50))
    
    def ajouter_aliment(self, cle, aliment):
        """Ajoute un aliment à la base de données."""
        self.aliments[cle.lower()] = aliment
    
    def rechercher_aliment(self, recherche):
        """Recherche un aliment par nom."""
        recherche = recherche.lower().strip()
        
        # Recherche exacte
        if recherche in self.aliments:
            return self.aliments[recherche]
        
        # Recherche partielle
        resultats = []
        for cle, aliment in self.aliments.items():
            if recherche in cle or recherche in aliment.nom.lower():
                resultats.append(aliment)
        
        if len(resultats) == 1:
            return resultats[0]
        elif len(resultats) > 1:
            return resultats
        
        return None
    
    def lister_aliments(self, categorie=None):
        """Liste tous les aliments disponibles."""
        return list(self.aliments.values())


class ComposantRepas:
    """Représente un composant d'un repas avec sa quantité."""
    
    def __init__(self, aliment, grammes):
        self.aliment = aliment
        self.grammes = grammes
    
    def get_calories(self):
        """Retourne les calories totales pour ce composant."""
        return self.aliment.get_calories(self.grammes)
    
    def get_nutriments(self):
        """Retourne les nutriments totaux pour ce composant."""
        return self.aliment.get_nutriments(self.grammes)
    
    def __str__(self):
        return f"{self.aliment.nom}: {self.grammes}g ({self.get_calories():.1f} kcal)"


class Repas:
    """Représente un repas composé de plusieurs aliments."""
    
    def __init__(self, nom="Repas sans nom"):
        self.nom = nom
        self.composants = []
        self.base_donnees = BaseDeDonneesAliments()
    
    def ajouter_composant(self, nom_aliment, grammes):
        """Ajoute un composant au repas."""
        aliment = self.base_donnees.rechercher_aliment(nom_aliment)
        
        if aliment is None:
            print(f"⚠️  Aliment '{nom_aliment}' non trouvé.")
            return False
        elif isinstance(aliment, list):
            print(f"⚠️  Plusieurs aliments correspondent à '{nom_aliment}':")
            for i, a in enumerate(aliment, 1):
                print(f"   {i}. {a.nom}")
            return False
        
        composant = ComposantRepas(aliment, grammes)
        self.composants.append(composant)
        print(f"✓ Ajouté: {composant}")
        return True
    
    def supprimer_composant(self, index):
        """Supprime un composant du repas par son index."""
        if 0 <= index < len(self.composants):
            supprime = self.composants.pop(index)
            print(f"✓ Supprimé: {supprime}")
            return True
        return False
    
    def get_total_calories(self):
        """Calcule le total des calories du repas."""
        return sum(c.get_calories() for c in self.composants)
    
    def get_total_nutriments(self):
        """Calcule le total des nutriments du repas."""
        total = {'calories': 0, 'proteines': 0, 'glucides': 0, 'lipides': 0}
        for composant in self.composants:
            nutriments = composant.get_nutriments()
            for cle in total:
                total[cle] += nutriments[cle]
        return total
    
    def afficher_composition(self):
        """Affiche la composition détaillée du repas."""
        print(f"\n{'='*60}")
        print(f"🍽️  {self.nom}")
        print(f"{'='*60}")
        
        if not self.composants:
            print("Aucun composant dans ce repas.")
            return
        
        print(f"\n{'Composant':<30} {'Quantité':>10} {'Calories':>12}")
        print(f"{'-'*60}")
        
        for composant in self.composants:
            print(f"{composant.aliment.nom:<30} {composant.grammes:>8}g {composant.get_calories():>10.1f} kcal")
        
        print(f"{'-'*60}")
        total = self.get_total_nutriments()
        print(f"{'TOTAL':<30} {'':>10} {total['calories']:>10.1f} kcal")
        print(f"\n📊 Répartition nutritionnelle:")
        print(f"   Protéines: {total['proteines']:.1f}g")
        print(f"   Glucides:  {total['glucides']:.1f}g")
        print(f"   Lipides:   {total['lipides']:.1f}g")
        print(f"{'='*60}\n")
    
    def analyser(self):
        """Analyse la composition nutritionnelle du repas."""
        total = self.get_total_nutriments()
        calories = total['calories']
        
        if calories == 0:
            print("Impossible d'analyser un repas vide.")
            return
        
        # Calcul des pourcentages caloriques
        # 1g protéines = 4 kcal, 1g glucides = 4 kcal, 1g lipides = 9 kcal
        kcal_proteines = total['proteines'] * 4
        kcal_glucides = total['glucides'] * 4
        kcal_lipides = total['lipides'] * 9
        
        pct_proteines = (kcal_proteines / calories) * 100
        pct_glucides = (kcal_glucides / calories) * 100
        pct_lipides = (kcal_lipides / calories) * 100
        
        print(f"\n📈 Analyse nutritionnelle de '{self.nom}':")
        print(f"   Calories totales: {calories:.1f} kcal")
        print(f"\n   Répartition énergétique:")
        print(f"   Protéines: {pct_proteines:.1f}% ({total['proteines']:.1f}g)")
        print(f"   Glucides:  {pct_glucides:.1f}% ({total['glucides']:.1f}g)")
        print(f"   Lipides:   {pct_lipides:.1f}% ({total['lipides']:.1f}g)")
        
        # Recommandations
        print(f"\n💡 Recommandations:")
        if 10 <= pct_proteines <= 20:
            print("   ✓ Apport en protéines équilibré")
        elif pct_proteines < 10:
            print("   ⚠️  Apport en protéines insuffisant")
        else:
            print("   ⚠️  Apport en protéines élevé")
        
        if 45 <= pct_glucides <= 65:
            print("   ✓ Apport en glucides équilibré")
        elif pct_glucides < 45:
            print("   ⚠️  Apport en glucides insuffisant")
        else:
            print("   ⚠️  Apport en glucides élevé")
        
        if 20 <= pct_lipides <= 35:
            print("   ✓ Apport en lipides équilibré")
        elif pct_lipides < 20:
            print("   ⚠️  Apport en lipides insuffisant")
        else:
            print("   ⚠️  Apport en lipides élevé")


class InterfaceUtilisateur:
    """Interface utilisateur en ligne de commande."""
    
    def __init__(self):
        self.repas_actuel = None
        self.base_donnees = BaseDeDonneesAliments()
    
    def afficher_menu_principal(self):
        """Affiche le menu principal."""
        print("\n" + "="*60)
        print("🍽️  CALCULATEUR DE CALORIES ET COMPOSITION DE REPAS")
        print("="*60)
        print("1. Créer un nouveau repas")
        print("2. Ajouter un composant au repas")
        print("3. Supprimer un composant du repas")
        print("4. Afficher la composition du repas")
        print("5. Analyser le repas")
        print("6. Rechercher un aliment")
        print("7. Lister tous les aliments")
        print("8. Quitter")
        print("="*60)
    
    def creer_repas(self):
        """Crée un nouveau repas."""
        nom = input("\nNom du repas: ").strip()
        if not nom:
            nom = "Repas sans nom"
        self.repas_actuel = Repas(nom)
        print(f"✓ Repas '{nom}' créé avec succès!")
    
    def ajouter_composant(self):
        """Ajoute un composant au repas actuel."""
        if self.repas_actuel is None:
            print("⚠️  Veuillez d'abord créer un repas (option 1).")
            return
        
        print("\nRecherche d'aliment (tapez 'liste' pour voir les aliments disponibles):")
        recherche = input("Nom de l'aliment: ").strip()
        
        if recherche.lower() == 'liste':
            self.lister_aliments()
            recherche = input("\nNom de l'aliment: ").strip()
        
        try:
            grammes = float(input("Quantité en grammes: "))
            if grammes <= 0:
                print("⚠️  La quantité doit être positive.")
                return
        except ValueError:
            print("⚠️  Veuillez entrer un nombre valide.")
            return
        
        self.repas_actuel.ajouter_composant(recherche, grammes)
    
    def supprimer_composant(self):
        """Supprime un composant du repas."""
        if self.repas_actuel is None or len(self.repas_actuel.composants) == 0:
            print("⚠️  Aucun repas ou repas vide.")
            return
        
        self.repas_actuel.afficher_composition()
        try:
            index = int(input("\nIndex du composant à supprimer (0 pour le premier): "))
            self.repas_actuel.supprimer_composant(index)
        except ValueError:
            print("⚠️  Veuillez entrer un index valide.")
    
    def lister_aliments(self):
        """Liste tous les aliments disponibles."""
        print("\n" + "="*60)
        print("📋 ALIMENT DISPONIBLES DANS LA BASE DE DONNÉES")
        print("="*60)
        aliments = self.base_donnees.lister_aliments()
        for aliment in aliments:
            print(f"  • {aliment.nom:30} - {aliment.calories_par_100g:4} kcal/100g")
        print(f"\nTotal: {len(aliments)} aliments")
        print("="*60)
    
    def rechercher_aliment(self):
        """Recherche un aliment."""
        recherche = input("\nNom de l'aliment à rechercher: ").strip()
        resultat = self.base_donnees.rechercher_aliment(recherche)
        
        if resultat is None:
            print(f"⚠️  Aucun aliment trouvé pour '{recherche}'.")
        elif isinstance(resultat, list):
            print(f"\nAliments trouvés pour '{recherche}':")
            for aliment in resultat:
                print(f"  • {aliment.nom:30} - {aliment.calories_par_100g:4} kcal/100g")
                print(f"    Protéines: {aliment.proteines}g, Glucides: {aliment.glucides}g, Lipides: {aliment.lipides}g")
        else:
            print(f"\n✓ Aliment trouvé:")
            print(f"  Nom: {resultat.nom}")
            print(f"  Calories: {resultat.calories_par_100g} kcal/100g")
            print(f"  Protéines: {resultat.proteines}g/100g")
            print(f"  Glucides: {resultat.glucides}g/100g")
            print(f"  Lipides: {resultat.lipides}g/100g")
    
    def executer(self):
        """Exécute l'interface utilisateur."""
        print("\n👋 Bienvenue dans le calculateur de calories!")
        
        while True:
            self.afficher_menu_principal()
            choix = input("\nVotre choix (1-8): ").strip()
            
            if choix == '1':
                self.creer_repas()
            elif choix == '2':
                self.ajouter_composant()
            elif choix == '3':
                self.supprimer_composant()
            elif choix == '4':
                if self.repas_actuel:
                    self.repas_actuel.afficher_composition()
                else:
                    print("⚠️  Veuillez d'abord créer un repas.")
            elif choix == '5':
                if self.repas_actuel:
                    self.repas_actuel.analyser()
                else:
                    print("⚠️  Veuillez d'abord créer un repas.")
            elif choix == '6':
                self.rechercher_aliment()
            elif choix == '7':
                self.lister_aliments()
            elif choix == '8':
                print("\n👋 Merci d'avoir utilisé le calculateur de calories. À bientôt!")
                break
            else:
                print("⚠️  Choix invalide. Veuillez sélectionner une option entre 1 et 8.")


def exemple_utilisation():
    """Montre un exemple d'utilisation programmatique."""
    print("\n" + "="*60)
    print("EXEMPLE D'UTILISATION PROGRAMMATIQUE")
    print("="*60)
    
    # Création d'un repas
    dejeuner = Repas("Déjeuner équilibré")
    
    # Ajout de composants
    dejeuner.ajouter_composant("poulet", 150)
    dejeuner.ajouter_composant("riz", 200)
    dejeuner.ajouter_composant("brocoli", 150)
    dejeuner.ajouter_composant("pomme", 120)
    
    # Affichage de la composition
    dejeuner.afficher_composition()
    
    # Analyse nutritionnelle
    dejeuner.analyser()
    
    # Exemple de calcul personnalisé
    print("\n🔢 Exemple de calcul personnalisé:")
    base = BaseDeDonneesAliments()
    aliment = base.rechercher_aliment("saumon")
    if aliment and not isinstance(aliment, list):
        quantite = 180  # grammes
        calories = aliment.get_calories(quantite)
        print(f"   {quantite}g de {aliment.nom} = {calories:.1f} kcal")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--exemple":
        exemple_utilisation()
    else:
        # Lancement de l'interface utilisateur
        interface = InterfaceUtilisateur()
        interface.executer()
