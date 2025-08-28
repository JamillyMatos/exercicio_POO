# Exercício 1 – Classe Pessoa
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Oi, eu sou {self.nome} e tenho {self.idade} anos de idade.")

    def fazer_aniversario(self):
        self.idade += 1
        print(f"Feliz aniversário, {self.nome}! Agora você tem {self.idade} anos.")


p1 = Pessoa("Lucas", 19)
p2 = Pessoa("Fernanda", 27)

p1.apresentar()
p1.fazer_aniversario()
p1.apresentar()

print("---")

p2.apresentar()
p2.fazer_aniversario()
p2.apresentar()