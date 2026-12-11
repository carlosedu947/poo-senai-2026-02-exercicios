# Aula 19 · Exercício 01 (sala): as docstrings do Ingresso
#
# A classe Ingresso já funciona. Falta a documentação: escreva uma docstring
# (o texto entre três aspas, na PRIMEIRA linha do bloco) em cada lugar abaixo,
# com exatamente estes textos:
#
#   na classe Ingresso:  Ingresso de cinema para uma sessão.
#   no __init__:         Cria o ingresso com o nome do filme e o preço da inteira.
#   no meia():           Retorna o preço da meia-entrada: metade da inteira.
#   no __str__:          Retorna o texto do ingresso, com o preço da inteira.
#
# Não mexa no código dos métodos. Rode antes de começar: os None mostram
# onde ainda falta docstring.
#
# SE TRAVAR, REVEJA:
#   docstring ................ aula 19, slide 5  https://poo.leoad.com.br/aulas/aula-19/#s5
#   o que não é docstring .... aula 19, slide 6  https://poo.leoad.com.br/aulas/aula-19/#s6



class Ingresso:
    """ingresso de cinema para uma sessão."""

    def __init__(self, filme, preco):
        """um ingresso para o filme Duna: R$ 40.00"""
        self.filme = filme
        self.preco = preco

    def meia(self):
        """Preço da meia: R$ 20.00"""
        return self.preco / 2

    def __str__(self):
        """ingresso de cinema para uma sessão, Valor R$ 40.00"""
        return f"{self.filme}: R$ {self.preco:.2f}"


# ===== TESTE (não altere estas linhas) =====
i1 = Ingresso("Duna", 40)
i2 = Ingresso("Wall-E", 25)

print(i1, "|", i2.meia())          # Duna: R$ 40.00 | 12.5
print(Ingresso.__doc__)            # Ingresso de cinema para uma sessão.
print(Ingresso.__init__.__doc__)   # Cria o ingresso com o nome do filme e o preço da inteira.
print(i1.meia.__doc__)             # Retorna o preço da meia-entrada: metade da inteira.
print(Ingresso.__str__.__doc__)    # Retorna o texto do ingresso, com o preço da inteira.

# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-19. O nome tem que ser ex01.py.
# ============================================================
# SAÍDA:
# Duna: R$ 40.00 | 12.5
# ingresso de cinema para uma sessão.
# um ingresso para o filme Duna: R$ 40.00
# Preço da meia: R$ 20.00
# ingresso de cinema para uma sessão, Valor R$ 40.00
