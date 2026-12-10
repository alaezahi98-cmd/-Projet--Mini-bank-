import os
os. system("cls")

"""
Mini bank = simulateur de gestion bancair.
simulation pédagogique = ne doit pas être utilisé pour des opérations financières réelles.
choix de conception :
- Un compte = un dictionnaire {numero, titulaire, solde, historique}.
- Tous les comptes sont stockés dans une liste (données en mémoire).
- Chaque opération est une fonction. Les fonctions de validation
  (saisir_montant, trouver_compte) sont réutilisées partout.
- Toutes les vérifications sont faites avant de modifier un solde :
  un refus ne change donc jamais rien.
- Aucune classe, aucune base de données, aucune bibliothèque externe.
"""
# fonction utilitaires
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
comptes = []

def trouver_compte(numero):
    for compte in comptes :
        if compte["numero"] == numero :
            return compte
        return None

def lire_montant():
    montant= int(input("montant (MAD) :"))
    if montant == "":
        print("Erreur : entrez un nombre entier")
        return None

  
    if montant not in "0123456789":
        print("Erreur : entrez un nombre entier")
        return None

    montant = int(montant)
    if montant <= 0:
        print("Erreur : le montant doit etre positif")
        return None
    return montant

def creer_compte():
    Nom = input("Nom :")
    if Nom == "":
      print("Erreur : Nom vide.").strip()
      if Nom == "":
        print("Erreur : Nom vide.")
        return
      numero = str(len(comptes)+ 1)
      compte = {"numero": numero, "nom": Nom, "solde": 0, "historique": []}

    comptes.append(compte)
    print("compte creé. Numero :" , numero)

def afficher_comptes():
    if len(comptes) == 0 :
        print("acune compte .")
        return
    for compte in comptes :
        print(compte["numero"] , "-" ,compte["nom"],"-",compte["solde"],"MAD")

def consulter_compte():
    compte = trouver_compte(input("entre le numero du compte :"))
    if compte is None :
        print("compte introuvable .")
        return
    print("Numero :",compte["Numero"])
    print("Nom    :",compte["Nom"])
    print("solde  :",compte["solde"] ,"MAD")        

def depot():
    compte = trouver_compte(input("Numero du compte : "))
    if compte is None:
        print("Compte introuvable.")
        return
    montant = lire_montant()
    if montant is None:
        return
    compte["solde"] = compte["solde"] + montant
    compte["historique"].append({"type": "Depot", "montant": montant, "solde": compte["solde"]})
    print("Depot OK. Nouveau solde :", compte["solde"], "MAD")    

def retrait():
    compte = trouver_compte(input("Numero du compte : "))
    if compte is None:
        print("Compte introuvable.")
        return
    montant = lire_montant()
    if montant is None:
        return
    if montant > compte["solde"]:
        print("Retrait refuse : solde insuffisant.")
        return
    compte["solde"] = compte["solde"] - montant
    compte["historique"].append(
        {"type": "Retrait", "montant": montant, "solde": compte["solde"]})
    print("Retrait OK. Nouveau solde :", compte["solde"], "MAD")  

def virement():
    source = trouver_compte(input("Compte qui envoie : "))
    destination = trouver_compte(input("Compte qui recoit : "))
    if source is None or destination is None:
        print("Un des comptes est introuvable.")
        return
    if source == destination:
        print("Les deux comptes doivent etre differents.")
        return
    def virement():
        source = trouver_compte(input("Compte qui envoie : "))
        destination = trouver_compte(input("Compte qui recoit : "))
        if source is None or destination is None:
          print("Un des comptes est introuvable.")
        return
    montant=lire_montant
    if source == destination:
        print("Les deux comptes doivent etre differents.")
        return
    montant=lire_montant
    if montant is None:
        return
    if montant < 0 :
         print("Erreur : le montant doit etre positif")
         return
    if montant >source["soled"]:
        print("Virement refuse : solde insuffisant.")
        return
    source["solde"] = source["solde"] - montant
    destination["solde"] = destination["solde"] + montant
    source["historique"].append({"type":"virement envoye" , "montant":montant ,"solde":source["solde"]})
    destination["historique"].append({"type":"virement recu" ,"montant":montant ,"solde":destination["solde"]})
    print("virement ok.")

def consulter_historique():
    numero = input("Numero du compte : ")
    compte = trouver_compte(numero)
    if compte is None:
        print("Compte introuvable.")
        return

    print("Historique de", compte["nom"], "(Numero", compte["numero"], "):")
    if len(compte["historique"]) == 0:
        print("Aucune operation.")
        return

    for opération in compte["historique"]:
        print( opération["type"], ":", opération["montant"], "MAD" "/" "Solde apres :", opération["solde"], "MAD")

def afficher_statistiques():
    nb_comptes = len(comptes)
    if nb_comptes == 0:
        print("Nombre de comptes : 0")
        print("Somme des soldes : 0 MAD")
        print("Compte au solde maximal : aucun")
        return
    somme = 0
    compte_max = comptes[0]
    for compte in comptes:
        somme = somme + compte["solde"]
        if compte["solde"] > compte_max["solde"]:
            compte_max = compte

    print("Nombre de comptes :", nb_comptes)
    print("Somme des soldes :", somme, "MAD")
    print("Compte au solde maximal :", compte_max["nom"], "(", compte_max["solde"], "MAD )")     

def afficher_menu():
    print("======Mini bank======") 
    print("1. Créer un compte")
    print("2. Afficher les comptes")
    print("3. Consulter un compte")      
    print("4. Effectuer un dépôt")
    print("5. Effectuer un retrait")
    print("6. Effectuer un virement")
    print("7. Consulter l’historique")
    print("8. Afficher les statistiques")
    print("8. Afficher les statistiques")
    print("9. Quitter")


while choix != "9" :
    afficher_menu()
    choix = input("votre choix :").strip()
    if choix == "1":
        creer_compte ()
    elif choix == "2":
        afficher_menu () 
    elif choix == "3":
        consulter_compte()
    elif choix == "4":
        depot() 
    elif choix == "5":
        retrait()
    elif choix == "6":
        virement()
    elif choix == "7":
        consulter_historique()
    elif choix == "8":
        afficher_statistiques()
    elif choix == "9":
        print("Au revoire.")
    else:
        print("Choix invalide : tapez un nombre de 1 à 9.")                      