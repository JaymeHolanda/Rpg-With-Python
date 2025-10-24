import Personagem

# Classe Guerreiro

class Guerreiro (Personagem):
    def __init__(self, nome, defesa, ataque, vida, mana, estamina, classe = "Guerreiro"):
        # Usamos o super por herança
        super().__init__(nome, defesa, ataque, classe, vida, mana, estamina)
        self.nome = nome
        self.vida *= 3
        self.defesa *= 1.5
        self.ataque *= 1.5
        self.mana *= 0.5   
        self.estamina *= 1.5
        
# Classe Mago 

class Mago(Personagem):
    def __init__(self, nome, defesa, ataque, vida, mana, estamina, classe = "Mago"):
        super().__init__(nome, defesa, ataque, vida, mana, estamina)
        self.nome = nome 
        self.vida *= 0.5
        self.defesa *= 0.5
        self.ataque *= 3
        self.mana *= 3   
        self.estamina *= 1
    def magia_de_fogo(self, alvo):
        custo_de_mana = 10
        self.mana = mana - custo_de_mana
        
# Classe Ladino 

class Ladino (Personagem): 
    def __init__(self, nome, defesa, ataque, vida, mana, estamina, classe = 'Ladino'):
        super().__init__(nome, defesa, ataque, vida, mana, estamina,)
        self.nome = nome 
        self.vida *= 0.5
        self.defesa *= 0.5
        self.ataque *= 3
        self.mana *= 0.5   
        self.estamina *= 3
        
            
        
        
        
        
        
        
