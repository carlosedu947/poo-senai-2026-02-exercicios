# 2ª VA · Parte prática · ex02.py: os filmes para assistir
#
# Os dois import já estão no arquivo. Escreva, ACIMA do bloco de teste:
#
# 1. A classe Filme:
#    - o __init__ recebe titulo e minutos e guarda os dois;
#    - para_dict() RETORNA um dicionário com as chaves "titulo" e
#      "minutos";
#    - de_dict(dados) é um @classmethod: RETORNA um Filme montado com os
#      valores do dicionário;
#    - o __repr__ RETORNA um texto como   Filme('Duna', 155)
#
# 2. A função salvar_filmes(lista, caminho): transforma cada filme em
#    dicionário e grava a lista inteira no arquivo, com json.dump
#    (modo "w", encoding="utf-8").
#
# 3. A função carregar_filmes(caminho): lê o arquivo com json.load e
#    RETORNA uma lista de objetos Filme. Se o arquivo não existe
#    (FileNotFoundError), RETORNA uma lista vazia.
#
# Não altere o teste. Rode a cada passo e compare a saída com o
# comentário ao lado de cada print.

import json
from pathlib import Path

class Filme:
    def __init__(self,titulo, minutos):
        self.titulo = titulo
        self.minutos = minutos

    def para_dict(self):
        return {"titulo": self.titulo, "minutos": self.minutos}

    @classmethod
    def de_dict(cls, dados):
        return cls(dados[titulo], dados[minutos])
    
filmes = [Filme('Duna',155)]
dados = []
for filme in filmes:
    dados.append(filme.para_dict())
print(dados)

def salvar_filmes(lista,caminho):
    with open("filmes.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados,arquivo)
        print(filmes[0]["filmes"]) 

def carregar_filmes(caminho):
    with open("filmes.json", "r", encoding="utf-8") as arquivo:
        filmes = json.load(arquivo)

carregados = [0]
for Filmes in de_volta:
    de_volta.append(Filme.de_dict(item))
print(de_volta[1].minutos)

# ===== TESTE (não altere estas linhas) =====
PASTA = Path(__file__).parent           # a pasta deste arquivo

fila = [Filme("Duna", 155), Filme("Up", 96), Filme("Coco", 105)]
print(fila[0])                          # Filme('Duna', 155)
print(fila[1].para_dict())              # {'titulo': 'Up', 'minutos': 96}

salvar_filmes([Filme("Teste", 1)], PASTA / "ex02.json")    # salva uma vez...
salvar_filmes(fila, PASTA / "ex02.json")                   # ...e de novo: substitui
de_volta = carregar_filmes(PASTA / "ex02.json")

print(de_volta)                         # [Filme('Duna', 155), Filme('Up', 96), Filme('Coco', 105)]
print(de_volta[2].minutos + 5)          # 110
print(carregar_filmes(PASTA / "nao_existe.json"))    # []

total = 0
for filme in de_volta:
    total = total + filme.minutos
print(total)                            # 356

print(Filme.de_dict({"titulo": "Soul", "minutos": 100}))    # Filme('Soul', 100)

# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta 2va. O nome tem que ser ex02.py.
#    (O arquivo ex02.json que o programa cria não precisa ser enviado.)
# ============================================================
# SAÍDA:
