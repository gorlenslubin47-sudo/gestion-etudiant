"""
Programme Principal - Système de Gestion d'Étudiants
Interface utilisateur en mode console avec menu interactif
"""

from gestion_classe import GestionClasse

def afficher_menu():
    """
    Affiche le menu principal du système
    """
    print("\n" + "="*50)
    print(" SYSTÈME DE GESTION D'ÉTUDIANTS")
    print("="*50)
    print("1.  Ajouter un étudiant")
    print("2.  Modifier un étudiant")
    print("3.  Supprimer un étudiant")
    print("4.  Ajouter une note")
    print("5.  Modifier une note")
    print("6.  Supprimer une note")
    print("7.  Afficher tous les étudiants")
    print("8.  Rechercher un étudiant")
    print("9.  Afficher le meilleur étudiant")
    print("10.  Afficher le classement")
    print("11.  Afficher les statistiques")
    print("12.  Quitter")
    print("="*50)

def menu_ajouter_etudiant(gestion):
    """
    Menu pour ajouter un étudiant
    """
    print("\n--- AJOUT D'UN ÉTUDIANT ---")
    
    # Saisie du matricule
    while True:
        matricule = input("Matricule (unique): ").strip()
        if matricule:
            break
        print("Le matricule ne peut pas être vide!")
    
    # Saisie du nom
    while True:
        nom = input("Nom complet: ").strip()
        if nom:
            break
        print("Le nom ne peut pas être vide!")
    
    # Saisie de l'âge
    while True:
        try:
            age = int(input("Âge (>= 16): "))
            if age >= 16:
                break
            else:
                print("L'âge doit être supérieur ou égal à 16 ans!")
        except ValueError:
            print("Veuillez entrer un nombre valide!")
    
    # Saisie de la filière
    while True:
        filiere = input("Filière: ").strip()
        if filiere:
            break
        print("La filière ne peut pas être vide!")
    
    gestion.ajouter_etudiant(matricule, nom, age, filiere)

def menu_modifier_etudiant(gestion):
    """
    Menu pour modifier un étudiant
    """
    print("\n--- MODIFICATION D'UN ÉTUDIANT ---")
    matricule = input("Matricule de l'étudiant à modifier: ").strip()
    
    if not gestion.matricule_existe(matricule):
        print(" Étudiant non trouvé!")
        return
    
    print("Laissez vide les champs que vous ne voulez pas modifier.")
    
    nouveau_nom = input("Nouveau nom (appuyez Entrée pour ignorer): ").strip()
    nouvel_age_str = input("Nouvel âge (appuyez Entrée pour ignorer): ").strip()
    nouvelle_filiere = input("Nouvelle filière (appuyez Entrée pour ignorer): ").strip()
    
    nouvel_age = None
    if nouvel_age_str:
        try:
            nouvel_age = int(nouvel_age_str)
        except ValueError:
            print("Âge invalide! Modification ignorée.")
    
    gestion.modifier_etudiant(matricule, nouveau_nom or None, nouvel_age, nouvelle_filiere or None)

def menu_supprimer_etudiant(gestion):
    """
    Menu pour supprimer un étudiant
    """
    print("\n--- SUPPRESSION D'UN ÉTUDIANT ---")
    matricule = input("Matricule de l'étudiant à supprimer: ").strip()
    gestion.supprimer_etudiant(matricule)

def menu_ajouter_note(gestion):
    """
    Menu pour ajouter une note
    """
    print("\n--- AJOUT D'UNE NOTE ---")
    matricule = input("Matricule de l'étudiant: ").strip()
    
    if not gestion.matricule_existe(matricule):
        print(" Étudiant non trouvé!")
        return
    
    try:
        note = float(input("Note (entre 0 et 100): "))
        gestion.ajouter_note_etudiant(matricule, note)
    except ValueError:
        print(" Veuillez entrer un nombre valide!")

def menu_modifier_note(gestion):
    """
    Menu pour modifier une note
    """
    print("\n--- MODIFICATION D'UNE NOTE ---")
    matricule = input("Matricule de l'étudiant: ").strip()
    
    if not gestion.matricule_existe(matricule):
        print(" Étudiant non trouvé!")
        return
    
    # Afficher les notes de l'étudiant
    gestion.afficher_notes_etudiant(matricule)
    
    try:
        index = int(input("Index de la note à modifier: "))
        nouvelle_note = float(input("Nouvelle note (entre 0 et 100): "))
        gestion.modifier_note_etudiant(matricule, index, nouvelle_note)
    except ValueError:
        print(" Veuillez entrer des valeurs valides!")

def menu_supprimer_note(gestion):
    """
    Menu pour supprimer une note
    """
    print("\n--- SUPPRESSION D'UNE NOTE ---")
    matricule = input("Matricule de l'étudiant: ").strip()
    
    if not gestion.matricule_existe(matricule):
        print(" Étudiant non trouvé!")
        return
    
    # Afficher les notes de l'étudiant
    gestion.afficher_notes_etudiant(matricule)
    
    try:
        index = int(input("Index de la note à supprimer: "))
        gestion.supprimer_note_etudiant(matricule, index)
    except ValueError:
        print(" Veuillez entrer un index valide!")

def menu_rechercher_etudiant(gestion):
    """
    Menu pour rechercher un étudiant
    """
    print("\n--- RECHERCHE D'UN ÉTUDIANT ---")
    print("1. Rechercher par matricule")
    print("2. Rechercher par nom")
    
    try:
        choix = int(input("Votre choix: "))
        
        if choix == 1:
            matricule = input("Matricule: ").strip()
            resultats = gestion.rechercher_etudiant("matricule", matricule)
            
            if resultats:
                print(f"\n {len(resultats)} étudiant(s) trouvé(s):")
                for etudiant in resultats:
                    etudiant.afficher_infos()
            else:
                print(" Aucun étudiant trouvé!")
        
        elif choix == 2:
            nom = input("Nom (ou partie du nom): ").strip()
            resultats = gestion.rechercher_etudiant("nom", nom)
            
            if resultats:
                print(f"\n {len(resultats)} étudiant(s) trouvé(s):")
                for etudiant in resultats:
                    etudiant.afficher_infos()
            else:
                print(" Aucun étudiant trouvé!")
        else:
            print(" Choix invalide!")
    except ValueError:
        print(" Veuillez entrer un nombre valide!")

def menu_classement(gestion):
    """
    Menu pour afficher le classement
    """
    print("\n--- CLASSEMENT DES ÉTUDIANTS ---")
    print("1. Du meilleur au moins bon")
    print("2. Du moins bon au meilleur")
    
    try:
        choix = int(input("Votre choix: "))
        
        if choix == 1:
            gestion.classer_etudiants("descendant")
        elif choix == 2:
            gestion.classer_etudiants("ascendant")
        else:
            print(" Choix invalide!")
    except ValueError:
        print(" Veuillez entrer un nombre valide!")

def main():
    """
    Fonction principale du programme
    """
    # Création du gestionnaire
    gestion = GestionClasse()
    
    print("\n BIENVENUE DANS LE SYSTÈME DE GESTION D'ÉTUDIANTS")
    
    
    # Boucle  du programme principale
    while True:
        afficher_menu()
        
        try:
            choix = int(input("\nVotre choix: "))
            
            if choix == 1:
                menu_ajouter_etudiant(gestion)
            
            elif choix == 2:
                menu_modifier_etudiant(gestion)
            
            elif choix == 3:
                menu_supprimer_etudiant(gestion)
            
            elif choix == 4:
                menu_ajouter_note(gestion)
            
            elif choix == 5:
                menu_modifier_note(gestion)
            
            elif choix == 6:
                menu_supprimer_note(gestion)
            
            elif choix == 7:
                gestion.afficher_etudiants()
            
            elif choix == 8:
                menu_rechercher_etudiant(gestion)
            
            elif choix == 9:
                gestion.meilleur_etudiant()
            
            elif choix == 10:
                menu_classement(gestion)
            
            elif choix == 11:
                gestion.afficher_statistiques()
            
            elif choix == 12:
                print("\n Au revoir! Merci d'avoir utilisé le système.")
         
                break
            
            else:
                print(" Choix invalide! Veuillez choisir entre 1 et 12.")
        
        except ValueError:
            print(" Veuillez entrer un nombre valide!")
        
        # Pause pour permettre à l'utilisateur de voir les résultats
        input("\nAppuyez sur Entrée pour continuer...")

# Point d'entrée du programme
if __name__ == "__main__":
    main()