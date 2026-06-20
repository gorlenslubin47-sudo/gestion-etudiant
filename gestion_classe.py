"""
Classe GestionClasse - Gestionnaire principal du système
Cette classe gère la liste des étudiants et toutes les opérations du système
"""

from etudiant import Etudiant

class GestionClasse:
    """
    Classe représentant le gestionnaire de la classe
    Attributs:
        liste_etudiants (list): Liste des objets Etudiant
    """
    
    def __init__(self):
        """
        Constructeur de la classe GestionClasse
        Initialise une liste vide pour stocker les étudiants
        """
        self.liste_etudiants = []
    
    def matricule_existe(self, matricule):
        """
        Vérifie si un matricule existe déjà dans la liste
        
        Args:
            matricule (str): Matricule à vérifier
        
        Returns:
            bool: True si le matricule existe, False sinon
        """
        for etudiant in self.liste_etudiants:
            if etudiant.matricule == matricule:
                return True
        return False
    
    def ajouter_etudiant(self, matricule, nom, age, filiere):
        """
        Ajoute un nouvel étudiant après validation des données
        
        Args:
            matricule (str): Matricule unique
            nom (str): Nom complet
            age (int): Âge
            filiere (str): Filière
        
        Returns:
            bool: True si l'ajout a réussi, False sinon
        """
        # Vérification que le matricule est unique
        if self.matricule_existe(matricule):
            print(f"Erreur: Le matricule {matricule} existe déjà!")
            return False
        
        # Vérification que le nom n'est pas vide
        if not nom or nom.strip() == "":
            print("Erreur: Le nom ne peut pas être vide!")
            return False
        
        # Vérification que l'âge est >= 16
        if age < 16:
            print(f"Erreur: L'âge {age} est invalide. Doit être >= 16 ans!")
            return False
        
        # Vérification que la filière est renseignée
        if not filiere or filiere.strip() == "":
            print("Erreur: La filière doit être renseignée!")
            return False
        
        # Création et ajout de l'étudiant
        nouvel_etudiant = Etudiant(matricule, nom, age, filiere)
        self.liste_etudiants.append(nouvel_etudiant)
        print(f" Étudiant {nom} ajouté avec succès!")
        return True
    
    def supprimer_etudiant(self, matricule):
        """
        Supprime un étudiant par son matricule
        
        Args:
            matricule (str): Matricule de l'étudiant à supprimer
        
        Returns:
            bool: True si la suppression a réussi, False sinon
        """
        for i, etudiant in enumerate(self.liste_etudiants):
            if etudiant.matricule == matricule:
                nom = etudiant.nom
                del self.liste_etudiants[i]
                print(f" Étudiant {nom} supprimé avec succès!")
                return True
        
        print(f"Erreur: Aucun étudiant trouvé avec le matricule {matricule}")
        return False
    
    def modifier_etudiant(self, matricule, nouveau_nom=None, nouvel_age=None, nouvelle_filiere=None):
        """
        Modifie les informations d'un étudiant
        
        Args:
            matricule (str): Matricule de l'étudiant à modifier
            nouveau_nom (str, optional): Nouveau nom
            nouvel_age (int, optional): Nouvel âge
            nouvelle_filiere (str, optional): Nouvelle filière
        
        Returns:
            bool: True si la modification a réussi, False sinon
        """
        for etudiant in self.liste_etudiants:
            if etudiant.matricule == matricule:
                # Modification du nom si fourni et valide
                if nouveau_nom and nouveau_nom.strip():
                    etudiant.nom = nouveau_nom
                    print(f"Nom modifié: {etudiant.nom}")
                
                # Modification de l'âge si fourni et valide
                if nouvel_age and nouvel_age >= 16:
                    etudiant.age = nouvel_age
                    print(f"Âge modifié: {etudiant.age}")
                elif nouvel_age and nouvel_age < 16:
                    print(f"Erreur: Âge {nouvel_age} invalide. Modification ignorée.")
                
                # Modification de la filière si fournie et valide
                if nouvelle_filiere and nouvelle_filiere.strip():
                    etudiant.filiere = nouvelle_filiere
                    print(f"Filière modifiée: {etudiant.filiere}")
                
                print(f" Informations de l'étudiant mises à jour!")
                return True
        
        print(f"Erreur: Aucun étudiant trouvé avec le matricule {matricule}")
        return False
    
    def rechercher_etudiant(self, critere, valeur):
        """
        Recherche un étudiant par matricule ou par nom
        
        Args:
            critere (str): 'matricule' ou 'nom'
            valeur (str): Valeur à rechercher
        
        Returns:
            list: Liste des étudiants correspondants
        """
        resultats = []
        
        if critere == "matricule":
            for etudiant in self.liste_etudiants:
                if etudiant.matricule == valeur:
                    resultats.append(etudiant)
        elif critere == "nom":
            # Recherche insensible à la casse
            valeur = valeur.lower()
            for etudiant in self.liste_etudiants:
                if valeur in etudiant.nom.lower():
                    resultats.append(etudiant)
        
        return resultats
    
    def afficher_etudiants(self):
        """
        Affiche la liste de tous les étudiants
        """
        if not self.liste_etudiants:
            print("\n Aucun étudiant enregistré dans la classe.")
            return
        
        print("\n" + "="*60)
        print(f" LISTE DES ÉTUDIANTS ({len(self.liste_etudiants)} étudiants)")
        print("="*60)
        
        for i, etudiant in enumerate(self.liste_etudiants, 1):
            print(f"{i}. {etudiant}")
        
        print("="*60)
    
    def meilleur_etudiant(self):
        """
        Trouve et affiche le meilleur étudiant (celui avec la plus haute moyenne)
        Utilise la fonction max() comme demandé
        
        Returns:
            Etudiant: Le meilleur étudiant, None si aucun étudiant
        """
        if not self.liste_etudiants:
            print("\n Aucun étudiant dans la classe.")
            return None
        
        # Utilisation de max() avec une fonction lambda pour comparer les moyennes
        meilleur = max(self.liste_etudiants, key=lambda e: e.calculer_moyenne())
        
        print("\n" + "="*50)
        print(" MEILLEUR ÉTUDIANT DE LA CLASSE ")
        print("="*50)
        meilleur.afficher_infos()
        
        return meilleur
    
    def classer_etudiants(self, ordre="descendant"):
        """
        Classe les étudiants selon leur moyenne
        Utilise sorted() comme demandé
        
        Args:
            ordre (str): 'descendant' (meilleur au moins bon) ou 'ascendant' (moins bon au meilleur)
        
        Returns:
            list: Liste triée des étudiants
        """
        if not self.liste_etudiants:
            print("\n Aucun étudiant dans la classe.")
            return []
        
        # Utilisation de sorted() avec une fonction lambda
        if ordre == "descendant":
            etudiants_tries = sorted(self.liste_etudiants, 
                                    key=lambda e: e.calculer_moyenne(), 
                                    reverse=True)
            print("\n" + "="*60)
            print(" CLASSEMENT - DU MEILLEUR AU MOINS BON")
            print("="*60)
        else:
            etudiants_tries = sorted(self.liste_etudiants, 
                                    key=lambda e: e.calculer_moyenne())
            print("\n" + "="*60)
            print(" CLASSEMENT - DU MOINS BON AU MEILLEUR")
            print("="*60)
        
        # Utilisation de enumerate() pour l'affichage
        for i, etudiant in enumerate(etudiants_tries, 1):
            moyenne = etudiant.calculer_moyenne()
            print(f"{i}. {etudiant.nom} - {etudiant.matricule} - Moyenne: {moyenne:.2f}")
        
        print("="*60)
        return etudiants_tries
    
    def afficher_statistiques(self):
        """
        Affiche les statistiques générales de la classe
        Utilise sum(), max(), min(), len() comme demandé
        """
        if not self.liste_etudiants:
            print("\n Aucun étudiant dans la classe. Impossible de générer les statistiques.")
            return
        
        # Nombre total d'étudiants
        nb_etudiants = len(self.liste_etudiants)
        
        # Calcul du nombre total de notes
        nb_notes_total = 0
        toutes_notes = []
        moyennes = []
        
        for etudiant in self.liste_etudiants:
            nb_notes_total += len(etudiant.notes)
            toutes_notes.extend(etudiant.notes)
            moyennes.append(etudiant.calculer_moyenne())
        
        # Calcul de la moyenne générale (sum() et len())
        moyenne_generale = sum(moyennes) / len(moyennes) if moyennes else 0
        
        # Plus forte et plus faible moyenne (max() et min())
        plus_forte_moyenne = max(moyennes) if moyennes else 0
        plus_faible_moyenne = min(moyennes) if moyennes else 0
        
        # Comptage des admis et échecs
        nb_admis = sum(1 for e in self.liste_etudiants if e.est_admis())
        nb_echec = nb_etudiants - nb_admis
        
        # Affichage des statistiques
        print("\n" + "="*60)
        print(" STATISTIQUES GÉNÉRALES DE LA CLASSE")
        print("="*60)
        print(f" Nombre total d'étudiants : {nb_etudiants}")
        print(f" Nombre total de notes : {nb_notes_total}")
        print(f" Moyenne générale de la classe : {moyenne_generale:.2f}/100")
        print(f" Plus forte moyenne : {plus_forte_moyenne:.2f}/100")
        print(f" Plus faible moyenne : {plus_faible_moyenne:.2f}/100")
        print(f" Étudiants admis (moyenne >= 60) : {nb_admis}")
        print(f" Étudiants en échec (moyenne < 60) : {nb_echec}")
        print("="*60)
    
    def ajouter_note_etudiant(self, matricule, note):
        """
        Ajoute une note à un étudiant spécifique
        
        Args:
            matricule (str): Matricule de l'étudiant
            note (float): Note à ajouter
        
        Returns:
            bool: True si l'ajout a réussi, False sinon
        """
        for etudiant in self.liste_etudiants:
            if etudiant.matricule == matricule:
                return etudiant.ajouter_note(note)
        
        print(f"Erreur: Aucun étudiant trouvé avec le matricule {matricule}")
        return False
    
    def afficher_notes_etudiant(self, matricule):
        """
        Affiche toutes les notes d'un étudiant
        
        Args:
            matricule (str): Matricule de l'étudiant
        
        Returns:
            bool: True si l'affichage a réussi, False sinon
        """
        for etudiant in self.liste_etudiants:
            if etudiant.matricule == matricule:
                print(f"\n Notes de {etudiant.nom} ({etudiant.matricule}):")
                if etudiant.notes:
                    for i, note in enumerate(etudiant.notes):
                        print(f"  [{i}] = {note}")
                    print(f"Moyenne: {etudiant.calculer_moyenne():.2f}")
                else:
                    print("  Aucune note enregistrée")
                return True
        
        print(f"Erreur: Aucun étudiant trouvé avec le matricule {matricule}")
        return False
    
    def modifier_note_etudiant(self, matricule, index, nouvelle_note):
        """
        Modifie une note d'un étudiant
        
        Args:
            matricule (str): Matricule de l'étudiant
            index (int): Index de la note à modifier
            nouvelle_note (float): Nouvelle valeur de la note
        
        Returns:
            bool: True si la modification a réussi, False sinon
        """
        for etudiant in self.liste_etudiants:
            if etudiant.matricule == matricule:
                return etudiant.modifier_note(index, nouvelle_note)
        
        print(f"Erreur: Aucun étudiant trouvé avec le matricule {matricule}")
        return False
    
    def supprimer_note_etudiant(self, matricule, index):
        """
        Supprime une note d'un étudiant
        
        Args:
            matricule (str): Matricule de l'étudiant
            index (int): Index de la note à supprimer
        
        Returns:
            bool: True si la suppression a réussi, False sinon
        """
        for etudiant in self.liste_etudiants:
            if etudiant.matricule == matricule:
                return etudiant.supprimer_note(index)
        
        print(f"Erreur: Aucun étudiant trouvé avec le matricule {matricule}")
        return False
    
    def afficher_etudiant_complet(self, matricule):
        """
        Affiche toutes les informations complètes d'un étudiant
        
        Args:
            matricule (str): Matricule de l'étudiant
        
        Returns:
            bool: True si l'affichage a réussi, False sinon
        """
        for etudiant in self.liste_etudiants:
            if etudiant.matricule == matricule:
                etudiant.afficher_infos()
                return True
        
        print(f"Erreur: Aucun étudiant trouvé avec le matricule {matricule}")
        return False