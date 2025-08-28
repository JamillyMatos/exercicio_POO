# Exercício 4 – Classe Aluno
class Aluno:
    def __init__(self, nome):
        self.nome = nome
        self.notas = []  

    def adicionar_nota(self, valor):
        self.notas.append(valor)

    def media(self):
        if len(self.notas) == 0:
            return 0
        return sum(self.notas) / len(self.notas)

    def situacao(self):
        return "Aprovado" if self.media() >= 7 else "Reprovado"


aluno1 = Aluno("Maria")

aluno1.adicionar_nota(8.0)
aluno1.adicionar_nota(6.5)
aluno1.adicionar_nota(7.5)

print(f"Média de {aluno1.nome}: {aluno1.media():.2f}")
print(f"Situação: {aluno1.situacao()}")
