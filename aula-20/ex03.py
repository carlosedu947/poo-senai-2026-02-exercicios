# Aula 20 · Exercício 03 (revisão para a 2ª VA): as quadras do clube
#
# Os três import já estão no arquivo. Escreva:
#
# 1. Reserva, uma classe ABSTRATA (herda de ABC):
#    - o __init__ recebe cliente, horas e id=None e guarda os três;
#    - valor() é um método ABSTRATO;
#    - to_params() RETORNA a tupla (self.tipo, self.cliente, self.horas);
#    - from_row(linha) é um @classmethod: desempacota a linha em
#      id, tipo, cliente, horas e RETORNA cls(cliente, horas, id);
#    - __str__ RETORNA, por exemplo:   #1 Lia (futsal, 2h): R$ 160.00
#
# 2. Duas filhas, cada uma com o atributo de classe tipo e o valor():
#    Futsal   tipo "futsal", 80 reais por hora
#    Volei    tipo "volei",  50 reais por hora
#
# 3. TIPOS, o dicionário que leva do texto à CLASSE, e a função
#    criar_reserva(linha): o tipo está em linha[1]. Se ele não está no
#    TIPOS:
#        raise ValueError(f"tipo desconhecido: {tipo}")
#    Senão, RETORNA o objeto montado pelo from_row da classe certa.
#
# 4. RepositorioReservas:
#    - o __init__ recebe o caminho, guarda e cria a tabela reservas, se
#      ela ainda não existe, com as colunas:
#          id INTEGER PRIMARY KEY AUTOINCREMENT, tipo TEXT NOT NULL,
#          cliente TEXT NOT NULL, horas INTEGER NOT NULL
#    - salvar(reserva) faz o INSERT com o to_params() e guarda em
#      reserva.id o id que o banco gerou (cursor.lastrowid);
#    - listar() RETORNA a lista de objetos, em ordem de id, cada um da
#      sua classe (use o criar_reserva);
#    - atualizar(reserva) faz o UPDATE do cliente e das horas na linha
#      que tem o id da reserva;
#    - remover(id) faz o DELETE da linha que tem esse id.
# Nenhum print dentro das classes nem da função.

import sqlite3
from abc import ABC, abstractmethod
from pathlib import Path


class Reserva(ABC):
    def __init__(self, cliente, horas, id=None):
        self.cliente = cliente
        self.horas = horas
        self.id = id

    @abstractmethod
    def valor(self):
        pass

    def to_params(self):
        return (self.tipo, self.cliente, self.horas)

    @classmethod
    def from_row(cls, linha):
        id, tipo, cliente, horas = linha
        return cls(cliente, horas, id)

    def __str__(self):
        return f"#{self.id} {self.cliente} ({self.tipo}, {self.horas}h): R$ {self.valor():.2f}"


class Futsal(Reserva):
    tipo = "futsal"

    def valor(self):
        return self.horas * 80


class Volei(Reserva):
    tipo = "volei"

    def valor(self):
        return self.horas * 50


TIPOS = {
    "futsal": Futsal,
    "volei": Volei,
}


def criar_reserva(linha):
    tipo = linha[1]
    if tipo not in TIPOS:
        raise ValueError(f"tipo desconhecido: {tipo}")
    return TIPOS[tipo].from_row(linha)


class RepositorioReservas:
    def __init__(self, caminho):
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS reservas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tipo TEXT NOT NULL,
                    cliente TEXT NOT NULL,
                    horas INTEGER NOT NULL
                )
            """)

    def salvar(self, reserva):
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO reservas (tipo, cliente, horas) VALUES (?, ?, ?)",
                reserva.to_params(),
            )
            reserva.id = cursor.lastrowid

    def listar(self):
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, tipo, cliente, horas FROM reservas ORDER BY id"
            ).fetchall()
        return [criar_reserva(linha) for linha in linhas]

    def atualizar(self, reserva):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute(
                "UPDATE reservas SET cliente = ?, horas = ? WHERE id = ?",
                (reserva.cliente, reserva.horas, reserva.id),
            )

    def remover(self, id):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM reservas WHERE id = ?", (id,))


# ===== TESTE (não altere estas linhas) =====
BANCO = Path(__file__).parent / "ex03.db"
with sqlite3.connect(BANCO) as conexao:
    conexao.execute("DROP TABLE IF EXISTS reservas")    # começa do zero a cada execução

repo = RepositorioReservas(BANCO)
lia = Futsal("Lia", 2)
print(lia.id)                           # None
repo.salvar(lia)
repo.salvar(Volei("Mateus", 1))
repo.salvar(Volei("Nina", 3))
print(lia.id)                           # 1

outro = RepositorioReservas(BANCO)      # como se o programa fechasse e abrisse de novo
reservas = outro.listar()
for r in reservas:
    print(r)
# #1 Lia (futsal, 2h): R$ 160.00
# #2 Mateus (volei, 1h): R$ 50.00
# #3 Nina (volei, 3h): R$ 150.00

total = 0
for r in reservas:
    total = total + r.valor()
print(total)                            # 360
print(isinstance(reservas[1], Volei))              # True

lia.horas = 3
repo.atualizar(lia)                     # a mesma linha, com as horas novas
repo.remover(2)
for r in repo.listar():
    print(r)
# #1 Lia (futsal, 3h): R$ 240.00
# #3 Nina (volei, 3h): R$ 150.00

with sqlite3.connect(BANCO) as conexao:
    print(conexao.execute("SELECT id, tipo, cliente, horas FROM reservas").fetchall())
# [(1, 'futsal', 'Lia', 3), (3, 'volei', 'Nina', 3)]

mensagem = "nenhum erro"
try:
    criar_reserva((9, "tenis", "Otto", 1))
except ValueError as erro:
    mensagem = str(erro)
print("Erro:", mensagem)                # Erro: tipo desconhecido: tenis

# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-20. O nome tem que ser ex03.py.
#    (O arquivo ex03.db que o programa cria não precisa ser enviado.)
# ============================================================
# SAÍDA:
# None
# 1
# #1 Lia (futsal, 2h): R$ 160.00
# #2 Mateus (volei, 1h): R$ 50.00
# #3 Nina (volei, 3h): R$ 150.00
# 360
# True
# #1 Lia (futsal, 3h): R$ 240.00
# #3 Nina (volei, 3h): R$ 150.00
# [(1, 'futsal', 'Lia', 3), (3, 'volei', 'Nina', 3)]
# Erro: tipo desconhecido: tenis
