# Aula 18 · Exercício 04 (casa, OBRIGATÓRIO): a estante de livros
#
# O CRUD completo da janela, com outro assunto. Copie para este arquivo o seu
# ex03 inteiro (com a sua solução) e troque os treinos por livros:
#
# Livro               titulo, autor e id=None. O __init__ recusa título
#                     vazio ("o título não pode ficar vazio") e autor vazio
#                     ("o autor não pode ficar vazio") com raise ValueError.
#                     from_row (@classmethod), to_params e
#                     __str__: Vidas Secas (Graciliano Ramos)
# RepositorioLivros   tabela livros (id, titulo TEXT NOT NULL, autor TEXT
#                     NOT NULL), com salvar, listar (em ordem de título),
#                     atualizar e remover.
# Estante(tk.Tk)      título da janela "Estante". Campos Título e Autor,
#                     botões Adicionar, Editar e Excluir, o Listbox e o
#                     self.status. Os mesmos métodos do ex03: atualizar_lista,
#                     selecionado, adicionar, excluir e editar.
# Avisos:             "Cadastrado: Vidas Secas", "Erro: ...",
#                     "Selecione um livro na lista", "Excluído: Vidas Secas".
# JanelaEdicao        título "Editar livro". Os dois campos abrem
#                     preenchidos; o salvar cria um Livro com o MESMO id,
#                     grava com atualizar, redesenha a lista da Estante,
#                     mostra "Atualizado: Vidas Secas" na Estante e fecha.
#
# No fim do arquivo, abra a janela com o banco ao lado do arquivo:
#   repo = RepositorioLivros(Path(__file__).parent / "ex04.db")
#   app = Estante(repo)
#   app.mainloop()
# Depois, faça cada teste na janela, na ordem (título e autor):
#   1. Vidas Secas e Graciliano Ramos; Capitães da Areia e Jorge Amado
#      -> a lista mostra os dois em ordem de título: Capitães da Areia primeiro
#   2. Dom Casmurro e autor vazio
#      -> Erro: o autor não pode ficar vazio, e a lista não muda
#   3. Dom Casmurro e Machado de Assis
#      -> Cadastrado: Dom Casmurro, e 3 livros na lista
#   4. Marque Dom Casmurro e clique em Editar. Apague o autor e clique em Salvar.
#      -> a janela Editar livro abre com Dom Casmurro e Machado de Assis;
#      no Salvar, Erro: o autor não pode ficar vazio, e ela continua aberta
#   5. Escreva Machado de Assis de novo, troque o título por Memórias Póstumas
#      e clique em Salvar.
#      -> a janela de edição fecha, Atualizado: Memórias Póstumas, e a lista
#      fica Capitães da Areia, Memórias Póstumas, Vidas Secas
#   6. Marque Vidas Secas, clique em Excluir e responda Sim.
#      -> Excluído: Vidas Secas
#   7. Feche a janela no X e rode de novo.
#      -> Capitães da Areia e Memórias Póstumas continuam lá
# Para começar do zero, feche a janela e apague o arquivo ex04.db.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   o molde ................. aula 18, slide 31  https://poo.leoad.com.br/aulas/aula-18/#s31
#   o UPDATE pelo id ........ aula 18, slide 6  https://poo.leoad.com.br/aulas/aula-18/#s6
#   a janela preenchida ..... aula 18, slide 13  https://poo.leoad.com.br/aulas/aula-18/#s13
#   o salvar da edição ...... aula 18, slide 18  https://poo.leoad.com.br/aulas/aula-18/#s18
#   testar clicando ......... aula 18, slide 27  https://poo.leoad.com.br/aulas/aula-18/#s27

import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-18. O nome tem que ser ex04.py.
#    (O arquivo ex04.db que o programa cria não precisa ser enviado.)
# ============================================================


class Livro:

    def __init__(self, titulo, autor, id=None):
        if titulo == "":
            raise ValueError("o título não pode ficar vazio")
        if autor == "":
            raise ValueError("o autor não pode ficar vazio")
        self.id = id
        self.titulo = titulo
        self.autor = autor

    @classmethod
    def from_row(cls, linha):
        id, titulo, autor = linha
        return cls(titulo, autor, id)

    def to_params(self):
        return (self.titulo, self.autor)

    def __str__(self):
        return f"{self.titulo} ({self.autor})"


class RepositorioLivros:

    def __init__(self, caminho):
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS livros (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    titulo TEXT NOT NULL,
                    autor TEXT NOT NULL
                )
            """)

    def salvar(self, livro):
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO livros (titulo, autor) VALUES (?, ?)",
                livro.to_params(),
            )
            livro.id = cursor.lastrowid

    def listar(self):
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, titulo, autor FROM livros ORDER BY titulo"
            ).fetchall()
        return [Livro.from_row(linha) for linha in linhas]

    def atualizar(self, livro):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute(
                "UPDATE livros SET titulo = ?, autor = ? WHERE id = ?",
                (livro.titulo, livro.autor, livro.id),
            )

    def remover(self, id):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM livros WHERE id = ?", (id,))


class Estante(tk.Tk):

    def __init__(self, repo):
        super().__init__()
        self.title("Estante")
        self.repo = repo
        self.livros = []

        self.rotulo_titulo = tk.Label(self, text="Título:")
        self.rotulo_titulo.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_titulo = tk.Entry(self, width=25)
        self.campo_titulo.grid(row=0, column=1, padx=8, pady=4)

        self.rotulo_autor = tk.Label(self, text="Autor:")
        self.rotulo_autor.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_autor = tk.Entry(self, width=25)
        self.campo_autor.grid(row=1, column=1, padx=8, pady=4)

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
        self.livros = self.repo.listar()
        self.lista.delete(0, tk.END)
        for livro in self.livros:
            self.lista.insert(tk.END, str(livro))

    def selecionado(self):
        selecao = self.lista.curselection()
        if not selecao:
            return None
        return self.livros[selecao[0]]

    def adicionar(self):
        try:
            titulo = self.campo_titulo.get().strip()
            autor = self.campo_autor.get().strip()
            livro = Livro(titulo, autor)
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.repo.salvar(livro)
        self.campo_titulo.delete(0, tk.END)
        self.campo_autor.delete(0, tk.END)
        self.atualizar_lista()
        self.status.config(text=f"Cadastrado: {livro.titulo}")

    def excluir(self):
        livro = self.selecionado()
        if livro is None:
            self.status.config(text="Selecione um livro na lista")
            return
        if not messagebox.askyesno("Excluir", f"Excluir {livro.titulo}?"):
            return
        self.repo.remover(livro.id)
        self.atualizar_lista()
        self.status.config(text=f"Excluído: {livro.titulo}")

    def editar(self):
        livro = self.selecionado()
        if livro is None:
            self.status.config(text="Selecione um livro na lista")
            return
        JanelaEdicao(self, livro)


class JanelaEdicao(tk.Toplevel):

    def __init__(self, app, livro):
        super().__init__(app)
        self.title("Editar livro")
        self.app = app
        self.livro = livro

        self.rotulo_titulo = tk.Label(self, text="Título:")
        self.rotulo_titulo.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_titulo = tk.Entry(self, width=25)
        self.campo_titulo.grid(row=0, column=1, padx=8, pady=4)

        self.rotulo_autor = tk.Label(self, text="Autor:")
        self.rotulo_autor.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_autor = tk.Entry(self, width=25)
        self.campo_autor.grid(row=1, column=1, padx=8, pady=4)

        self.botao_salvar = tk.Button(self, text="Salvar", command=self.salvar)
        self.botao_salvar.grid(row=2, column=0, columnspan=2, pady=4)

        self.status = tk.Label(self, text="")
        self.status.grid(row=3, column=0, columnspan=2, pady=4)

        self.campo_titulo.insert(0, livro.titulo)
        self.campo_autor.insert(0, livro.autor)

    def salvar(self):
        try:
            titulo = self.campo_titulo.get().strip()
            autor = self.campo_autor.get().strip()
            novo = Livro(titulo, autor, self.livro.id)
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.app.repo.atualizar(novo)
        self.app.atualizar_lista()
        self.app.status.config(text=f"Atualizado: {novo.titulo}")
        self.destroy()


repo = RepositorioLivros(Path(__file__).parent / "ex04.db")
app = Estante(repo)
app.mainloop()
