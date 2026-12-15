# 2ª VA · Parte prática · ex01.py: a vitrine da cantina
#
# Escreva a classe Produto, ACIMA do bloco de teste.
#
# - o __init__ recebe nome, preco e quantidade. Guarda o nome e o preço
#   e grava a quantidade com self.quantidade = quantidade, para passar
#   pelo setter;
# - quantidade é uma property com setter. O setter RECUSA valor negativo
#   com raise ValueError("quantidade não pode ser negativa") e guarda o
#   valor em self._quantidade;
# - repor(unidades) soma as unidades à quantidade;
# - vender(unidades) tira as unidades da quantidade, passando pelo
#   setter: se faltar produto, é o setter que recusa;
# - em_falta() RETORNA True se a quantidade é zero, e False se não é;
# - total() RETORNA o preço vezes a quantidade;
# - o __str__ RETORNA um texto como "Coxinha: 10 un. a R$ 7.00".
#
# Não altere o teste. Rode a cada passo e compare a saída com o
# comentário ao lado de cada print.
class Produto:
    def __init__(self,nome,preco,quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    @property
    def quantidade (self):
        return self._quantidade

    @quantidade.setter
    def quantidade (self,quantidade):
        if quantidade <= 0:
            raise ValueError("Quantidade não pode ser negativa")
            self._quantidade = quantidade

class repor:                                                       #Fiquei em dúvida se criava uma nova class ou uma nova função
    def __init__(self,nome,preco,quantiade,unidades):
        super().__init__(nome,preco,quantidade)
        self.unidades = unidades

    def repor(self):
        return self.quantidade + self.unidades

class vender:
    def __init__(self,nome,preco,quantidade,unidades):
        super().__init__(nome,preco,quantidade)
        self.unidades = unidades

    def em_falta(self,nome,quantiade):
        self.nome = nome
        self.quantidade = quantidade
        if self.quantidade <= 0:
            return "True"
        else:
            return "False"

    def total(self):
        return self.preco * self.quantidade

# ===== TESTE (não altere estas linhas) =====
coxinha = Produto("Coxinha", 7, 10)
print(coxinha)                          # Coxinha: 10 un. a R$ 7.00

coxinha.repor(5)
print(coxinha.quantidade)               # 15
coxinha.vender(3)
print(coxinha)                          # Coxinha: 12 un. a R$ 7.00
print(coxinha.total())                  # 84
print(coxinha.em_falta())               # False

try:
    coxinha.vender(20)
except ValueError as erro:
    print("recusado:", erro)            # recusado: quantidade não pode ser negativa
print(coxinha.quantidade)               # 12

try:
    Produto("Suco", 5, -1)
    criado = "sim"
except ValueError:
    criado = "não"
print("criado:", criado)                # criado: não

pastel = Produto("Pastel", 9, 2)
pastel.vender(2)
print(pastel.em_falta())                # True

vitrine = [coxinha, pastel, Produto("Suco", 5, 4)]
valor = 0
for produto in vitrine:
    print(produto)
    valor = valor + produto.total()
# Coxinha: 12 un. a R$ 7.00
# Pastel: 0 un. a R$ 9.00
# Suco: 4 un. a R$ 5.00
print(f"Total: R$ {valor:.2f}")         # Total: R$ 104.00

# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta 2va. O nome tem que ser ex01.py.
# ============================================================
# SAÍDA:














# class Repor(unidades):
#     def __init__(self,nome,preco,quantiade,unidades):
#         sueper().__init__(nome,preco,quantidade)
#         self.unidades = unidades
        
#     def valor(self):
#         return self.quantidade + self.unidade