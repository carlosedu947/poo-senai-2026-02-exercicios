# Aula 19 · Exercício 03 (sala): o verificador de docstrings
#
# 1. Escreva a função sem_docstring(itens): recebe uma lista de classes e
#    métodos e RETORNA uma lista com o __name__ de cada item cujo __doc__
#    é None. Use um for e um if.
#
# 2. Escreva a função primeira_linha(item): RETORNA a primeira linha da
#    docstring do item. Use item.__doc__.strip().split("\n")[0]: o strip()
#    tira a quebra de linha do começo, que algumas docstrings têm.
#    Se o item não tiver docstring, RETORNA o texto (sem docstring).
#
# 3. Rode. O seu sem_docstring(minhas) vai mostrar o que ainda falta
#    documentar nas classes da transportadora: escreva essas docstrings,
#    com o texto que você quiser, e também uma docstring em cada uma das
#    suas duas funções.
#    Rode de novo até a lista ficar vazia: [].
#
# Nenhum print dentro das funções.
#
# SE TRAVAR, REVEJA:
#   __name__ ................ aula 19, slide 12  https://poo.leoad.com.br/aulas/aula-19/#s12
#   várias linhas ........... aula 19, slide 9  https://poo.leoad.com.br/aulas/aula-19/#s9
#   docstring na herança .... aula 19, slide 11  https://poo.leoad.com.br/aulas/aula-19/#s11

from abc import ABC, abstractmethod


class Entrega(ABC):
    """Uma entrega da transportadora."""

    def __init__(self, destino, peso):
        """Cria a entrega com o destino e o peso em quilos."""
        self.destino = destino
        self.peso = peso

    @abstractmethod
    def frete(self):
        """Retorna o valor do frete desta entrega.

        Cada tipo de entrega calcula do seu jeito.
        """


class Normal(Entrega):

    def frete(self):
        """Retorna o peso vezes 5."""
        return self.peso * 5


class Expressa(Entrega):
    """Entrega expressa: chega no mesmo dia e paga uma taxa a mais."""

    def __init__(self, destino, peso, taxa):
        super().__init__(destino, peso)
        self.taxa = taxa

    def frete(self):
        return self.peso * 5 + self.taxa


def sem_docstring(itens):
    """Retorna os nomes dos itens que não têm docstring."""
    faltando = []
    for item in itens:
        if item.__doc__ is None:
            faltando.append(item.__name__)
    return faltando

def primeira_linha(item):
    """Retorna a primeira linha da docstring do item, ou (sem docstring)."""
    if item.__doc__ is None:
        return "(sem docstring)"
    return item.__doc__.strip().split("\n")[0]

# ===== TESTE (não altere estas linhas) =====
class Rascunho:
    def calcular(self):
        """
        Ainda não faz nada.

        Falta escrever a conta.
        """


def ajudante():
    return 1


print(sem_docstring([Rascunho, Rascunho.calcular, ajudante, len]))    # ['Rascunho', 'ajudante']
print(primeira_linha(Rascunho))              # (sem docstring)
print(primeira_linha(Rascunho.calcular))     # Ainda não faz nada.
print(primeira_linha(Entrega.frete))         # Retorna o valor do frete desta entrega.

minhas = [Entrega, Entrega.__init__, Entrega.frete, Normal, Normal.frete,
          Expressa, Expressa.__init__, Expressa.frete, sem_docstring, primeira_linha]
print(sem_docstring(minhas))                 # []

e1 = Normal("Anápolis", 4)
e2 = Expressa("Goiânia", 4, 15)
print(e1.frete(), e2.frete())                # 20 35

# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-19. O nome tem que ser ex03.py.
# ============================================================
# SAÍDA:
# ['Rascunho', 'ajudante']
# (sem docstring)
# Ainda não faz nada.
# Retorna o valor do frete desta entrega.
# ['Normal', '__init__', 'frete']
# 20 35
