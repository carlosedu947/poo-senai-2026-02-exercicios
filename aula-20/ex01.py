# Aula 20 · Exercício 01 (revisão para a 2ª VA): a revenda de tênis
#
# Os dois import já estão no arquivo. Escreva:
#
# 1. A classe Tenis:
#    - o __init__ recebe modelo, tamanho e preco. Guarda o modelo e o
#      tamanho e grava o preço com self.preco = preco, para passar
#      pelo setter;
#    - preco é uma property com setter que recusa zero ou negativo:
#          raise ValueError("preço inválido")
#    - para_dict() RETORNA um dicionário com as chaves "modelo",
#      "tamanho" e "preco";
#    - de_dict(dados) é um @classmethod: RETORNA um Tenis montado com
#      os valores do dicionário;
#    - __repr__ RETORNA, por exemplo:   Tenis('Air Max', 41, 650)
#
# 2. A função salvar_tenis(lista, caminho): transforma cada tênis em
#    dicionário e grava a lista inteira no arquivo, com json.dump
#    (modo "w", encoding="utf-8").
#
# 3. A função carregar_tenis(caminho): lê o arquivo com json.load e
#    RETORNA uma lista de objetos Tenis. Se o arquivo não existe
#    (FileNotFoundError), RETORNA uma lista vazia.
# Nenhum print dentro da classe nem das funções.

import json
from pathlib import Path


class Tenis:
    def __init__(self,modelo,tamanho,preco):
        self.modelo = modelo
        self.tamanho = tamanho
        self.preco = preco

    @property
    def preco(self):
        return self._preco
   
    @preco.setter
    def preco(self,valor):
        if valor <= 0:
            raise ValueError("preço inválido")
        self._preco = valor

    def para_dict(self):
        return {
            "modelo": self.modelo,
            "tamanho": self. tamanho,
            "preco": self.preco
            }

    @classmethod
    def de_dict(cls,dados):
        return cls (
            modelo=dados["modelo"],
            tamanho=dados["tamanho"],
            preco=dados["preco"]
        )

    def __repr__(self):
        return f"{self.__class__.__name__}({self.modelo!r}, {self.tamanho!r}, {self.preco!r})"

def salvar_tenis(lista, caminho):
    dados = [tenis.para_dict() for tenis in lista]
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False,indent=4)

def carregar_tenis(caminho):
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            return [Tenis.de_dict(item) for item in dados]
    except FileNotFoundError:
        return[]


# ===== TESTE (não altere estas linhas) =====
PASTA = Path(__file__).parent           # a pasta deste arquivo

estoque = [
    Tenis("Air Max", 41, 650),
    Tenis("Old Skool", 38, 320),
    Tenis("Dunk Low", 40, 900),
]
print(estoque[0])                       # Tenis('Air Max', 41, 650)
print(estoque[1].para_dict())
# {'modelo': 'Old Skool', 'tamanho': 38, 'preco': 320}

salvar_tenis([Tenis("Teste", 35, 1)], PASTA / "ex01.json")   # salva uma vez...
salvar_tenis(estoque, PASTA / "ex01.json")                   # ...e de novo: substitui
de_volta = carregar_tenis(PASTA / "ex01.json")

print(de_volta)
# [Tenis('Air Max', 41, 650), Tenis('Old Skool', 38, 320), Tenis('Dunk Low', 40, 900)]
print(de_volta[2].preco + 50)           # 950
print(carregar_tenis(PASTA / "nao_existe.json"))    # []

mais_barato = de_volta[0]
grandes = []
total = 0
for t in de_volta:
    total = total + t.preco
    if t.preco < mais_barato.preco:
        mais_barato = t
    if t.tamanho >= 40:
        grandes.append(t.modelo)
print(mais_barato)                      # Tenis('Old Skool', 38, 320)
print(grandes)                          # ['Air Max', 'Dunk Low']
print(total)                            # 1870

try:
    de_volta[0].preco = 0
except ValueError as erro:
    print("recusado:", erro)            # recusado: preço inválido
print(de_volta[0].preco)                # 650

try:
    Tenis.de_dict({"modelo": "Falso", "tamanho": 40, "preco": -5})
    criado = "sim"
except ValueError:
    criado = "não"
print("criado:", criado)                # criado: não

# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-20. O nome tem que ser ex01.py.
#    (O arquivo ex01.json que o programa cria não precisa ser enviado.)
# ============================================================
# SAÍDA:
# Tenis('Air Max', 41, 650)
# {'modelo': 'Old Skool', 'tamanho': 38, 'preco': 320}
# [Tenis('Air Max', 41, 650), Tenis('Old Skool', 38, 320), Tenis('Dunk Low', 40, 900)]
# 950
# []
# Tenis('Old Skool', 38, 320)
# ['Air Max', 'Dunk Low']
# 1870
# recusado: preço inválido
# 650
# criado: não
