# Exercício 3 – Classe Retangulo
class Retangulo:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    def area(self):
        return self.largura * self.altura

    def perimetro(self):
        return 2 * (self.largura + self.altura)

r1 = Retangulo(5, 3) 

print(f"Área do retângulo: {r1.area()}")
print(f"Perímetro do retângulo: {r1.perimetro()}")
