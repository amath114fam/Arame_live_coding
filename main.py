class Tache:
    def __init__(self, titre, description, categorie):
        self.titre = titre
        self.description = description
        self.categorie = categorie

    def __str__(self):
        print(f"{self.titre} | {self.description} | {self.categorie}")
class Categorie:
    def __init__(self):
        self.categories = []

    def ajout_categorie(self, nom):
        if nom in self.categories:
            print("La catégorie existe déjà")
        else :
            self.categories.append(nom)
            print(f"La catégorie {nom} est ajoutée avec succès")
    
    def modifier_categorie(self, nom_category, nom):
        if nom_category in self.categories:
            index = self.categories.index(nom_category)  #index() pour récupérer l'index d'un élément dans une liste
            self.categories[index] = nom
            print("catégorie modifié avec succès")
        else:
            print("La catégorie que tu veux modifier n'existe pas")
    
    def supprimer_categorie(self, nom):
        for index, element in enumerate(self.categories, 1):
            print(f"{index}. {element}")
        if nom in self.categories:
            self.categories.remove(nom)
            print("Catégorie supprimée avec succès")
            print(f"{self.categories}")
        else:
            print("Cette catégorie n'existe pas")

    def liste_categorie(self):
        if self.categories:
            for element in self.categories:
                print(element)
        else : 
            print("Aucun catégorie enregistré")


class Depense(Tache):
    def __init__(self, titre, description, categorie, montant):
        self.montant = montant
        super().__init__(titre, description, categorie)

    
    def __str__(self):
            """Permet d'afficher un objet de type Depense"""
            return f"{self.categorie} | {self.titre} {self.description} {self.montant}"
    


class GestionDepense:
    def __init__(self):
        self.list_depenses = []
    
        self.category = Categorie()

    def ajout_depense(self, titre, description, categorie, montant):
        if not titre.isalpha():
            raise ValueError("Titre invalide")
        
        if not description.isalpha():
            raise ValueError("description invalide")
        
        if categorie not in self.category.categories:
            raise ValueError("Catégorie inexistante")
        
        if not montant.isdigit() or int(montant) < 0:
            raise ValueError("Montant invalide")
        
        depense = Depense(titre, description, categorie, montant)
        self.list_depenses.append(depense)
        print("Dépense ajoutée")
    
    def modifier_depense(self, indice, new_titre = None, new_description = None, new_categorie = None, new_montant = None):

        if not self.list_depenses:
            print("La liste des dépenses est vide")
        else:
            for index, depense in enumerate(self.list_depenses, 1):
                print(f"{index}. {depense}")

            if indice > len(self.list_depenses):
                print("L'indice de cette dépense n'existe pas ")
            else:
                if new_titre != None or new_titre != "":
                    self.list_depenses[index -1].titre = new_titre
                else:
                    self.list_depenses[index -1].titre = self.list_depenses[index -1].titre
                
                if new_description != None or new_description != "":
                    self.list_depenses[index -1].description = new_description
                else:
                    self.list_depenses[index -1].description = self.list_depenses[index -1].description
                
                if new_categorie != None or new_categorie != "":
                    self.list_depenses[index -1].categorie = new_categorie
                else:
                    self.list_depenses[index -1].categorie = self.list_depenses[index -1].categorie

                if new_montant != None or new_montant != "":
                    self.list_depenses[index -1].montant = new_montant
                else:
                    self.list_depenses[index -1].montant = self.list_depenses[index -1].montant

                print("Dépense modifiée")
    
    def liste_depenses(self):
        if not self.list_depenses:
            print("La liste des dépenses est des dépenses est vide")
        else :
            for depense in self.list_depenses:
                print(depense)


class Menu:
    def __init__(self):
        self.gestion_depense = GestionDepense()

    def lancer(self):
        while True:
            menu_title = "MENU"
            print(menu_title.center(80, "*"))
            #Menu 
            print("1. Ajout depense \n" \
            "2. Modifier une depense \n" \
            "3. Liste des depenses \n" \
            "4. Ajout d'une categorie \n" \
            "5. Modification categorie \n" \
            "6. Suppression d'une categorie \n" \
            "7. Liste categories \n"
            "8. Quitter")
            
            #Récupère le choix de l'utilisateur
            choix = input("Veuillez entrer un nombre : ")
            
            match choix:
                case "1":
                    print("*" * 10)
                    titre = input("Titre : ").strip()
                    description = input("Description : ").strip()
                    categorie = input("Catégorie : ").strip()
                    montant = input("Montant : ").strip()
                    print("*" * 10)
                    self.gestion_depense.ajout_depense(titre, description, categorie, montant)
                    print("*" * 10)
                case "2":
                    print("*" * 10)
                    indice = int(input("Dépense Numéro : "))
                    titre = input("Titre : ").strip()
                    description = input("Description : ").strip()
                    categorie = input("Catégorie : ").strip()
                    montant = input("Montant : ").strip()
                    print("*" * 10)
                    self.gestion_depense.modifier_depense(indice, titre, description, categorie, montant)
                    print("*" * 10)
                case "3":
                    self.gestion_depense.liste_depenses()
                case "4":
                    categorie = input("Categorie : ").strip()
                    self.gestion_depense.category.ajout_categorie(categorie)
                case "5":
                    print("*" * 10)
                    categori_e = input("Nom : ").strip()
                    new_categorie = input("Nouvelle catégorie : ").strip()
                    print("*" * 10)
                    self.gestion_depense.category.modifier_categorie(categori_e, new_categorie)
                    print("*" * 10)
                case "6":
                    print("*" * 10)
                    nom_categorie = input("Nom : ").strip()
                    print("*" * 10)
                    self.gestion_depense.category.supprimer_categorie(nom_categorie)
                    print("*" * 10)
                case "7":
                    self.gestion_depense.category.liste_categorie()
                case _:
                    exit()


menu = Menu()
menu.lancer()



                    
                    

                    




