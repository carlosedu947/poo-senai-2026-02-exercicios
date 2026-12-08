# Aula 18 · Exercício 03 (sala): o CRUD completo, os três botões
#
# O Treino, o RepositorioTreinos (com salvar, listar, atualizar e remover), a
# JanelaEdicao e metade da janela Diario estão prontos: atualizar_lista() e
# selecionado(). Escreva os três métodos que os botões chamam:
#
# adicionar() dentro de um try, lê a atividade (sem os espaços das pontas),
# converte os minutos com int() e cria o Treino. Se der
# ValueError, mostra "Erro: " e a mensagem no self.status e para.
# Se deu certo: salva no repositório, limpa os dois campos,
# redesenha a lista e mostra "Cadastrado: Natação" (com a
# atividade) no self.status.
# excluir() usa self.selecionado(). Se for None, mostra "Selecione um
# treino na lista" e para. Senão, pergunta com
# messagebox.askyesno("Excluir", "Excluir Corrida?") (com a
# atividade). Se a resposta for não, para. Se for sim: remove do
# repositório PELO ID, redesenha a lista e mostra
# "Excluído: Corrida".
# editar() usa self.selecionado(). Se for None, mostra "Selecione um
# treino na lista" e para. Senão, abre a JanelaEdicao(self, treino).
#
# SE TRAVAR, REVEJA:
#   adicionar e excluir ..... aula 17, slide 30  https://poo.leoad.com.br/aulas/aula-17/#s30
#   askyesno ................ aula 17, slide 21  https://poo.leoad.com.br/aulas/aula-17/#s21
#   índice × id ............. aula 17, slide 34  https://poo.leoad.com.br/aulas/aula-17/#s34
#   o editar() .............. aula 18, slide 10  https://poo.leoad.com.br/aulas/aula-18/#s10
#   int() de texto .......... aula 16, slide 37  https://poo.leoad.com.br/aulas/aula-16/#s37
#   o banco guarda .......... aula 18, slide 27  https://poo.leoad.com.br/aulas/aula-18/#s27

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
        self.treinos = []                   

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
repo = RepositorioTreinos(Path(__file__).parent / "ex03.db")
app = Diario(repo)
app.mainloop()

# ===== TESTE NA JANELA =====
# A janela abre vazia. Rode e faça cada teste, na ordem (atividade e minutos):
# 1. atividade vazia e 20, depois Yoga e cinquenta
# -> Erro: a atividade não pode ficar vazia
# -> Erro: invalid literal for int() with base 10: 'cinquenta'
# 2. Natação e 45, depois Corrida e 30
# -> Cadastrado: Corrida, os campos ficam vazios, e a lista mostra
# Corrida: 30 min e Natação: 45 min
# 3. Clique em Editar sem marcar nada; depois, em Excluir sem marcar nada.
# -> Selecione um treino na lista, nas duas vezes
# 4. Marque a Natação, clique em Editar, troque os minutos por 60 e Salvar.
# -> Atualizado: Natação, e a lista mostra Natação: 60 min
# 5. Marque a Corrida, clique em Excluir e responda Não; depois, Sim.
# -> a pergunta é Excluir Corrida?; no Não, nada muda;
# no Sim, Excluído: Corrida, e fica só Natação: 60 min
# 6. Feche a janela no X e rode de novo.
# -> a janela abre com Natação: 60 min
# Para começar do zero, feche a janela e apague o arquivo ex03.db da pasta
# aula-18.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-18. O nome tem que ser ex03.py.
# (O arquivo ex03.db que o programa cria não precisa ser enviado.)
# ============================================================
