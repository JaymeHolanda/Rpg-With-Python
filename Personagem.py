# aqui ficará as classes (blue print), a classe é como se fosse a ficha
# do personagem. Dentro dela 

class Personagem:
    #init é o construtor da classe e o self refere-se ao proprio objeto a ser contruido
    def __init__(self, nome, defesa, ataque, classe, vida, mana, estamina):
        self.nome = nome
        self.classe = classe
        self.vida = 20   #Valor base para sub-claseses
        self.mana = 20  #Valor base para sub-claseses
        self.defesa = 20 #Valor base para sub-claseses
        self.estamina = 20 #Valor base para sub-claseses
        self.ataque = 10  #Valor base para sub-claseses
# metodo de ataque 
def ataque (self, alvo): 
    alvo.vida -= self.ataque
    
    