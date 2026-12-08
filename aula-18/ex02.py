# Aula 18 · Exercício 02 (sala): salvar a edição no banco
#
# O Treino e a janela Diario estão prontos, e a JanelaEdicao já abre
# preenchida. Faltam duas partes:
#
# (1) RepositorioTreinos.atualizar(treino) grava o treino no banco com
# UPDATE treinos SET atividade = ?, minutos = ? WHERE id = ?
# e os valores (treino.atividade, treino.minutos, treino.id).
# Use o with sqlite3.connect(self.caminho) como nos outros métodos.
# (2) JanelaEdicao.salvar() dentro de um try, lê a atividade (sem os espaços
# das pontas), converte os minutos com int() e cria um Treino NOVO com o
# MESMO id: Treino(atividade, minutos, self.treino.id). Se der ValueError,
# mostra no self.status DESTA janela "Erro: " e a mensagem, e para (a
# janela continua aberta). Se deu certo, tudo passa pela App, que esta
# janela guarda em self.app: grava o treino novo com o atualizar do
# repositório da App, redesenha a lista da App, mostra "Atualizado:
# Corrida" (com a atividade) no status da App e, por fim, fecha esta
# janela (só esta, não o programa).
#
# SE TRAVAR, REVEJA:
#   o UPDATE pelo id ........ aula 18, slide 6  https://poo.leoad.com.br/aulas/aula-18/#s6
#   atualizar e remover ..... aula 14, slide 26  https://poo.leoad.com.br/aulas/aula-14/#s26
#   quem é quem ............. aula 18, slide 15  https://poo.leoad.com.br/aulas/aula-18/#s15
#   o salvar da edição ...... aula 18, slide 18  https://poo.leoad.com.br/aulas/aula-18/#s18
#   editou e não gravou ..... aula 18, slide 20  https://poo.leoad.com.br/aulas/aula-18/#s20
#   int() de texto .......... aula 16, slide 37  https://poo.leoad.com.br/aulas/aula-16/#s37

import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox


class Treino:

    def __init__(self, atividade, minutos, id=None):
        if atividade == "":
            raise ValueError("a atividade não pode ficar vazia")
        if minutos <= 0:
            raise ValueError("os minutos têm que ser maiores que zero")
        self.id = id
        self.atividade = atividade
        self.minutos = minutos

    @classmethod
    def from_row(cls, linha):
        id, atividade, minutos = linha
        return cls(atividade, minutos, id)

    def to_params(self):
        return (self.atividade, self.minutos)

    def __str__(self):
        return f"{self.atividade}: {self.minutos} min"


class RepositorioTreinos:

    def __init__(self, caminho):
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS treinos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    atividade TEXT NOT NULL,
                    minutos INTEGER NOT NULL
                )
            """)

    def salvar(self, treino):
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO treinos (atividade, minutos) VALUES (?, ?)",
                treino.to_params(),
            )
            treino.id = cursor.lastrowid

    def listar(self):
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, atividade, minutos FROM treinos ORDER BY atividade"
            ).fetchall()
        return [Treino.from_row(linha) for linha in linhas]

    def atualizar(self, treino):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute(
                "UPDATE treinos SET atividade = ?, minutos = ? WHERE id = ?",
                (treino.atividade, treino.minutos, treino.id),
            )

    def remover(self, id):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM treinos WHERE id = ?", (id,))


class Diario(tk.Tk):

    def __init__(self, repo):
        super().__init__()
        self.title("Diário de treinos")
        self.repo = repo
        self.treinos = []                   #

        self.rotulo_atividade = tk.Label(self, text="Atividade:")
        self.rotulo_atividade.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_atividade = tk.Entry(self, width=25)
        self.campo_atividade.grid(row=0, column=1, padx=8, pady=4)

        self.rotulo_minutos = tk.Label(self, text="Minutos:")
        self.rotulo_minutos.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_minutos = tk.Entry(self, width=25)
        self.campo_minutos.grid(row=1, column=1, padx=8, pady=4)

        self.botao_adicionar = tk.Button(self, text="Adicionar", command=self.adicionar)
        self.botao_adicionar.grid(row=2, column=0, columnspan=2, pady=4)

        self.lista = tk.Listbox(self, width=40, height=8)
        self.lista.grid(row=3, column=0, columnspan=2, padx=8, pady=8)

        self.botao_editar = tk.Button(self, text="Editar", command=self.editar)
        self.botao_editar.grid(row=4, column=0, pady=4)
        self.botao_excluir = tk.Button(self, text="Excluir", command=self.excluir)
        self.botao_excluir.grid(row=4, column=1, pady=4)

        self.status = tk.Label(self, text="")
        self.status.grid(row=5, column=0, columnspan=2, pady=4)

        self.atualizar_lista()

    def atualizar_lista(self):
        self.treinos = self.repo.listar()
        self.lista.delete(0, tk.END)
        for treino in self.treinos:
            self.lista.insert(tk.END, str(treino))

    def selecionado(self):
        selecao = self.lista.curselection()
        if not selecao:
            return None
        return self.treinos[selecao[0]]

    def adicionar(self):
        try:
            atividade = self.campo_atividade.get().strip()
            minutos = int(self.campo_minutos.get())
            treino = Treino(atividade, minutos)
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.repo.salvar(treino)
        self.campo_atividade.delete(0, tk.END)
        self.campo_minutos.delete(0, tk.END)
        self.atualizar_lista()
        self.status.config(text=f"Cadastrado: {treino.atividade}")

    def excluir(self):
        treino = self.selecionado()
        if treino is None:
            self.status.config(text="Selecione um treino na lista")
            return
        if not messagebox.askyesno("Excluir", f"Excluir {treino.atividade}?"):
            return
        self.repo.remover(treino.id)
        self.atualizar_lista()
        self.status.config(text=f"Excluído: {treino.atividade}")

    def editar(self):
        treino = self.selecionado()
        if treino is None:
            self.status.config(text="Selecione um treino na lista")
            return
        JanelaEdicao(self, treino)


class JanelaEdicao(tk.Toplevel):

    def __init__(self, app, treino):
        super().__init__(app)              
        self.title("Editar treino")
        self.app = app
        self.treino = treino

        self.rotulo_atividade = tk.Label(self, text="Atividade:")
        self.rotulo_atividade.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_atividade = tk.Entry(self, width=25)
        self.campo_atividade.grid(row=0, column=1, padx=8, pady=4)

        self.rotulo_minutos = tk.Label(self, text="Minutos:")
        self.rotulo_minutos.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_minutos = tk.Entry(self, width=25)
        self.campo_minutos.grid(row=1, column=1, padx=8, pady=4)

        self.botao_salvar = tk.Button(self, text="Salvar", command=self.salvar)
        self.botao_salvar.grid(row=2, column=0, columnspan=2, pady=4)

        self.status = tk.Label(self, text="")
        self.status.grid(row=3, column=0, columnspan=2, pady=4)

        self.campo_atividade.insert(0, treino.atividade)   
        self.campo_minutos.insert(0, treino.minutos)

    def salvar(self):
        try:
            atividade = self.campo_atividade.get().strip()
            minutos = int(self.campo_minutos.get())
            novo = Treino(atividade, minutos, self.treino.id)   
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.app.repo.atualizar(novo)
        self.app.atualizar_lista()
        self.app.status.config(text=f"Atualizado: {novo.atividade}")
        self.destroy()


# ===== ABRIR A JANELA (não altere estas linhas) =====
repo = RepositorioTreinos(Path(__file__).parent / "ex02.db")
if len(repo.listar()) == 0:  # banco vazio: treinos para testar
    repo.salvar(Treino("Yoga", 50))  # id 1
    repo.salvar(Treino("Corida", 3))  # id 2, com dois erros de digitação
app = Diario(repo)
app.mainloop()

# ===== TESTE NA JANELA =====
# A janela abre com Corida: 3 min e Yoga: 50 min. A Corida entrou com dois
# erros de digitação: o certo é Corrida, 30 minutos. Rode e faça cada teste,
# na ordem, com a mesma janela de edição aberta:
# 1. Marque a Corida e clique em Editar. Troque a atividade por Corrida
# (com um espaço sobrando no fim) e os minutos por trinta. Clique em Salvar.
# -> Erro: invalid literal for int() with base 10: 'trinta'
# no aviso da janela de edição, que continua aberta
# 2. Troque os minutos por 0 e clique em Salvar.
# -> Erro: os minutos têm que ser maiores que zero, e a janela continua aberta
# 3. Troque os minutos por 30 e clique em Salvar.
# -> a janela de edição fecha; na principal, Atualizado: Corrida,
# e a lista mostra Corrida: 30 min e Yoga: 50 min (2 linhas, não 3)
# 4. Feche a janela no X e rode de novo.
# -> continua Corrida: 30 min: a correção foi para o banco
# Para recomeçar com a Corida errada, feche a janela e apague o arquivo
# ex02.db da pasta aula-18.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-18. O nome tem que ser ex02.py.
# (O arquivo ex02.db que o programa cria não precisa ser enviado.)
# ============================================================
