# Aula 20 · Exercício 02 (revisão para a 2ª VA): a barbearia
#
# O import do abc já está no arquivo. Escreva:
#
# 1. Servico, uma classe ABSTRATA (herda de ABC):
#    - o __init__ recebe cliente e guarda;
#    - preco() é um método ABSTRATO;
#    - __str__ RETORNA, por exemplo:   Caio: R$ 40.00
#
# 2. Três filhas, cada uma com o seu preco():
#    Corte RETORNA 40, Barba RETORNA 25 e Combo RETORNA 55.
#
# 3. A fábrica:
#    - SERVICOS é um dicionário que leva do texto à CLASSE, com as
#      chaves "corte", "barba" e "combo";
#    - criar_servico(tipo, cliente) RETORNA um objeto da classe certa.
#      Se o tipo não está no dicionário:
#          raise ValueError(f"Serviço desconhecido: {tipo}")
#
# 4. Duas regras de desconto. Cada uma é uma função que recebe o valor
#    e RETORNA o desconto em reais:
#    sem_desconto(valor) RETORNA 0;
#    fidelidade(valor) RETORNA 10% do valor (valor * 10 / 100).
#
# 5. Comanda: o __init__ recebe servico e calcular_desconto (a FUNÇÃO,
#    sem rodar) e guarda os dois. total() RETORNA o preço do serviço
#    menos o desconto que a função guardada calcula para esse preço.
# Nenhum print dentro das classes nem das funções.

from abc import ABC, abstractmethod


class Servico(ABC):
    def __init__(self, cliente):
        self.cliente = cliente

    @abstractmethod
    def preco(self):
        pass

    def __str__(self):
        return f"{self.cliente}: R$ {self.preco():.2f}"


class Corte(Servico):
    def preco(self):
        return 40


class Barba(Servico):
    def preco(self):
        return 25


class Combo(Servico):
    def preco(self):
        return 55


SERVICOS = {
    "corte": Corte,
    "barba": Barba,
    "combo": Combo,
}


def criar_servico(tipo, cliente):
    if tipo not in SERVICOS:
        raise ValueError(f"Serviço desconhecido: {tipo}")
    return SERVICOS[tipo](cliente)


def sem_desconto(valor):
    return 0


def fidelidade(valor):
    return valor * 10 / 100


class Comanda:
    def __init__(self, servico, calcular_desconto):
        self.servico = servico
        self.calcular_desconto = calcular_desconto

    def total(self):
        preco = self.servico.preco()
        return preco - self.calcular_desconto(preco)


# ===== TESTE (não altere estas linhas) =====
caio = criar_servico("corte", "Caio")
davi = criar_servico("combo", "Davi")
print(caio)                             # Caio: R$ 40.00
print(davi)                             # Davi: R$ 55.00
print(isinstance(davi, Servico), len(SERVICOS))    # True 3

c1 = Comanda(caio, sem_desconto)
c2 = Comanda(davi, fidelidade)
print(c1.total(), c2.total())           # 40 49.5

c1.calcular_desconto = fidelidade       # a regra muda; a Comanda, não
print(c1.total())                       # 36.0


def aniversario(valor):                 # regra nova: nenhuma linha muda na Comanda
    return valor / 2


print(Comanda(criar_servico("barba", "Enzo"), aniversario).total())    # 12.5

caixa = 0
for tipo in ["corte", "barba", "combo", "corte"]:
    caixa = caixa + Comanda(criar_servico(tipo, "Cliente"), sem_desconto).total()
print(caixa)                            # 160

aviso = "nenhum"
try:
    criar_servico("luzes", "Gabi")
except ValueError as erro:
    aviso = str(erro)
print(aviso)                            # Serviço desconhecido: luzes

try:
    Servico("Hugo")
    generico = "nasceu"
except TypeError:
    generico = "recusado"
print("Serviço genérico:", generico)    # Serviço genérico: recusado

# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-20. O nome tem que ser ex02.py.
# ============================================================
# SAÍDA:
# Caio: R$ 40.00
# Davi: R$ 55.00
# True 3
# 40 49.5
# 36.0
# 12.5
# 160
# Serviço desconhecido: luzes
# Serviço genérico: recusado
