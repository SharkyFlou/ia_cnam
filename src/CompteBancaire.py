class CompteBancaire:
    def __init__(self, titulaire:str = "Swag", solde:int = 0)->None:
        self.titulaire = titulaire
        self.solde = solde
        
    def deposer(self, montant:int) ->None:
        self.solde += montant
        
    def retirer(self, montant:int) ->None:
        if(self.solde > montant):
            self.solde -= montant
        else:
            raise ValueError("Pas assez d'argent mskn")
            
    def afficher_sold(self):
        print(f"{self.titulaire} a {self.solde} €")