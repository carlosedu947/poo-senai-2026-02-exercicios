# Aula 17 · Exercício 02 (sala): as despesas do mês
#
# A Despesa e o RepositorioDespesas estão prontos, e a janela já está montada
# no __init__ da classe Despesas. Faltam os dois métodos:
#
# atualizar_lista()  relê as despesas do banco (self.repo.listar()) e guarda
#                    em self.despesas. Apaga o Listbox e insere str(despesa)
#                    de cada uma, na mesma ordem. Depois, mostra no
#                    self.total a soma dos valores, com 2 casas:
#                    Total: R$ 316.70
# adicionar()        lê a descrição (sem os espaços das pontas) e o valor,
#                    converte o valor com float e cria a Despesa. Se der
#                    ValueError (valor que não é número, ou a própria Despesa
#                    recusando), mostra no self.status "Erro: " seguido da
#                    mensagem do erro, e para. Se der certo: salva no
#                    repositório, limpa os dois campos, chama
#                    self.atualizar_lista() e mostra "Salvo: Mercado"
#                    (com a descrição) no self.status.
#
# SE TRAVAR, REVEJA:
#   App(repo) .............. aula 17, slide 29  https://poo.leoad.com.br/aulas/aula-17/#s29
#   adicionar e excluir .... aula 17, slide 30  https://poo.leoad.com.br/aulas/aula-17/#s30
#   float() no try ......... aula 16, slide 35  https://poo.leoad.com.br/aulas/aula-16/#s35
#   except ... as erro ..... aula 04, slide 15  https://poo.leoad.com.br/aulas/aula-04/#s15
#   o banco guarda ......... aula 17, slide 33  https://poo.leoad.com.br/aulas/aula-17/#s33

import sqlite3
import tkinter as tk
from pathlib import Path


class Despesa:
    def __init__(self, descricao, valor, id=None):
        if descricao == "":
            raise ValueError("a descrição não pode ficar vazia")
        if valor <= 0:
            raise ValueError("o valor tem que ser maior que zero")
        self.id = id
        self.descricao = descricao
        self.valor = valor

    @classmethod
    def from_row(cls, linha):
        id, descricao, valor = linha
        return cls(descricao, valor, id)

    def to_params(self):
        return (self.descricao, self.valor)

    def __str__(self):
        return f"{self.descricao}: R$ {self.valor:.2f}"


class RepositorioDespesas:
    def __init__(self, caminho):
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS despesas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    descricao TEXT NOT NULL,
                    valor REAL NOT NULL
                )
            """)

    def salvar(self, despesa):
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO despesas (descricao, valor) VALUES (?, ?)",
                despesa.to_params(),
            )
            despesa.id = cursor.lastrowid

    def listar(self):
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, descricao, valor FROM despesas ORDER BY descricao"
            ).fetchall()
        return [Despesa.from_row(linha) for linha in linhas]


class Despesas(tk.Tk):
    def __init__(self, repo):
        super().__init__()
        self.title("Despesas")
        self.repo = repo
        self.despesas = []

        self.campo_descricao = tk.Entry(self, width=25)
        self.campo_descricao.grid(row=0, column=0, padx=8, pady=4)
        self.campo_valor = tk.Entry(self, width=10)
        self.campo_valor.grid(row=0, column=1, padx=8, pady=4)
        self.botao_adicionar = tk.Button(self, text="Adicionar", command=self.adicionar)
        self.botao_adicionar.grid(row=0, column=2, padx=8, pady=4)
        self.lista = tk.Listbox(self, width=45, height=8)
        self.lista.grid(row=1, column=0, columnspan=3, padx=8, pady=8)
        self.total = tk.Label(self, text="Total: R$ 0.00")
        self.total.grid(row=2, column=0, columnspan=3, pady=4)
        self.status = tk.Label(self, text="")
        self.status.grid(row=3, column=0, columnspan=3, pady=4)
        self.atualizar_lista()

# atualizar_lista()  relê as despesas do banco (self.repo.listar()) e guarda
#                    em self.despesas. Apaga o Listbox e insere str(despesa)
#                    de cada uma, na mesma ordem. Depois, mostra no
#                    self.total a soma dos valores, com 2 casas:
#                    Total: R$ 316.70
    def atualizar_lista(self):
        self.lista.delete(0, tk.END)           
        for despesa in self.despesas:            
            self.lista.insert(tk.END, despesa)


# adicionar()        lê a descrição (sem os espaços das pontas) e o valor,
#                    converte o valor com float e cria a Despesa. Se der
#                    ValueError (valor que não é número, ou a própria Despesa
#                    recusando), mostra no self.status "Erro: " seguido da
#                    mensagem do erro, e para. Se der certo: salva no
#                    repositório, limpa os dois campos, chama
#                    self.atualizar_lista() e mostra "Salvo: Mercado"
#                    (com a descrição) no self.status.
    def adicionar(self):
        descricao = self.campo_descricao.get().strip()
        valor_str = self.campo_valor.get().strip()

        if not descricao:
            self.status.config(text="Erro:A descrição n pode ficar vazia")
            return

        try:
            valor = float(valor_str)
        except ValueError:
            self.status.config(text="Erro:O valor tem q ser um número")
            return

        despesa = Despesa(descricao, valor)
        self.repo.salvar(despesa)
        self.campo_descricao.delete(0, tk.END)
        self.campo_valor.delete(0, tk.END)
        self.atualizar_lista()
        self.status.config(text=f"Salvo: {descricao}")




# ===== ABRIR A JANELA (não altere estas linhas) =====
repo = RepositorioDespesas(Path(__file__).parent / "ex02.db")
app = Despesas(repo)
app.mainloop()

# ===== TESTE NA JANELA =====
# Rode e faça cada teste, na ordem (descrição e valor -> o que aparece).
# Apague os campos antes de cada um, se ainda tiverem texto.
#   1.   Mercado   (com espaços) e 312.4
#      -> Salvo: Mercado, a lista mostra Mercado: R$ 312.40,
#         Total: R$ 312.40, e os dois campos ficam vazios
#   2. Transporte e 4.3
#      -> as duas na lista, em ordem alfabética, e Total: R$ 316.70
#   3. Luz e abc            -> Erro: could not convert string to float: 'abc'
#   4. descrição vazia e 10 -> Erro: a descrição não pode ficar vazia
#   5. Gás e 0              -> Erro: o valor tem que ser maior que zero
#      Nos testes 3, 4 e 5, a lista e o total não mudam.
#   6. Feche a janela no X e rode de novo.
#      -> a janela já abre com Mercado e Transporte, e Total: R$ 316.70
# Os números valem para a primeira rodada, com o banco vazio. Para começar
# do zero, feche a janela e apague o arquivo ex02.db da pasta aula-17.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-17. O nome tem que ser ex02.py.
#    (O arquivo ex02.db que o programa cria não precisa ser enviado.)
# ============================================================


