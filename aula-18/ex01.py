# Aula 18 · Exercício 01 (sala): abrir a edição já preenchida
#
# O Treino, o RepositorioTreinos e a janela Diario estão prontos, e a
# JanelaEdicao já tem os campos e o botão Salvar (por enquanto, o Salvar só
# fecha a janela: gravar no banco é o ex02). Faltam duas partes:
#
# (1) Diario.editar() usa self.selecionado(). Se for None, mostra no
# self.status "Selecione um treino na lista" e para.
# Senão, abre a janela de edição: JanelaEdicao(self, treino).
# (2) No fim do __init__ da JanelaEdicao, os dois campos já abrem preenchidos
# com os dados do treino: um .insert(0, ...) em cada campo, com a
# atividade e os minutos.
#
# SE TRAVAR, REVEJA:
#   linha marcada ........... aula 17, slide 7  https://poo.leoad.com.br/aulas/aula-17/#s7
#   nada marcado ............ aula 17, slide 8  https://poo.leoad.com.br/aulas/aula-17/#s8
#   o editar() .............. aula 18, slide 10  https://poo.leoad.com.br/aulas/aula-18/#s10
#   tk.Toplevel ............. aula 18, slide 12  https://poo.leoad.com.br/aulas/aula-18/#s12
#   a janela preenchida ..... aula 18, slide 13  https://poo.leoad.com.br/aulas/aula-18/#s13
#   testar clicando ......... aula 18, slide 27  https://poo.leoad.com.br/aulas/aula-18/#s27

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
        self.destroy()  


# ===== ABRIR A JANELA (não altere estas linhas) =====
repo = RepositorioTreinos(Path(__file__).parent / "ex01.db")
if len(repo.listar()) == 0:  # banco vazio: treinos para testar
    repo.salvar(Treino("Natação", 45))  # id 1
    repo.salvar(Treino("Corrida", 30))  # id 2
    repo.salvar(Treino("Yoga", 50))  # id 3
app = Diario(repo)
app.mainloop()

# ===== TESTE NA JANELA =====
# A janela abre com Corrida, Natação e Yoga, em ordem de atividade. A Corrida
# está na linha 0 da tela, mas o id dela é 2. Rode e faça cada teste, na ordem:
# 1. Clique em Editar sem marcar nada.
# -> Selecione um treino na lista, e nenhuma janela nova abre
# 2. Marque a Natação e clique em Editar.
# -> abre a janela Editar treino, com Natação e 45 nos campos
# 3. Clique em Salvar.
# -> a janela de edição fecha; a principal continua aberta
# 4. Marque a Yoga e clique em Editar.
# -> a janela abre com Yoga e 50 (os dados da linha marcada)
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
# Feche a janela principal no X para o programa terminar.

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-18. O nome tem que ser ex01.py.
# (O arquivo ex01.db que o programa cria não precisa ser enviado.)
# ============================================================
