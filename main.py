
def afficher_menu():
    print("\n=== GESTION DES TACHES ===")
    print("1. Ajouter une tache")
    print("2. Afficher les taches")
    print("3. Rechercher une tache")
    print("4. Modifier une tache")
    print("5. Supprimer une tache")
    print("6. Marquer comme terminee")
    print("0. Quitter")


def lancer_application():
    taches = []

    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            titre = input("Titre de la tache : ").strip()

            if titre == "":
                print("Le titre ne peut pas etre vide.")
            else:
                taches.append({"titre": titre, "terminee": False})
                print("Tache ajoutee avec succes.")

        elif choix == "2":
            if not taches:
                print("La liste des taches est vide.")
            else:
                print("\n--- Liste des taches ---")

                for index, tache in enumerate(taches, start=1):
                    if tache["terminee"]:
                        etat = "Terminee"
                    else:
                        etat = "A faire"

                    print(f"{index}. {tache['titre']} - {etat}")

        elif choix == "3":
            mot_cle = input("Mot-cle a rechercher : ").strip()
            trouve = False

            for index, tache in enumerate(taches, start=1):
                if mot_cle.lower() in tache["titre"].lower():
                    print(f"{index}. {tache['titre']}")
                    trouve = True

            if not trouve:
                print("Aucune tache trouvee.")

        elif choix == "4":
            if not taches:
                print("La liste des taches est vide.")
            else:
                numero = input("Numero de la tache a modifier : ")

                if not numero.isdigit():
                    print("Numero invalide.")
                elif int(numero) < 1 or int(numero) > len(taches):
                    print("Tache introuvable.")
                else:
                    titre = input("Nouveau titre : ").strip()

                    if titre == "":
                        print("Le titre ne peut pas etre vide.")
                    else:
                        taches[int(numero) - 1]["titre"] = titre
                        print("Tache modifiee avec succes.")

        elif choix == "5":
            if not taches:
                print("La liste des taches est vide.")
            else:
                numero = input("Numero de la tache a supprimer : ")

                if not numero.isdigit():
                    print("Numero invalide.")
                elif int(numero) < 1 or int(numero) > len(taches):
                    print("Tache introuvable.")
                else:
                    confirmation = input("Confirmer la suppression (oui/non) : ")

                    if confirmation.lower() == "oui":
                        taches.pop(int(numero) - 1)
                        print("Tache supprimee avec succes.")
                    else:
                        print("Suppression annulee.")

        elif choix == "6":
            if not taches:
                print("La liste des taches est vide.")
            else:
                numero = input("Numero de la tache terminee : ")

                if not numero.isdigit():
                    print("Numero invalide.")
                elif int(numero) < 1 or int(numero) > len(taches):
                    print("Tache introuvable.")
                else:
                    tache = taches[int(numero) - 1]

                    if tache["terminee"]:
                        print("Cette tache est deja terminee.")
                    else:
                        tache["terminee"] = True
                        print("Tache marquee comme terminee.")

        elif choix == "0":
            print("Au revoir !")
            break

        else:
            print("Choix invalide.")


lancer_application()
