# Aula 18 · Exercício 05 (casa, OBRIGATÓRIO): o pet shop, com três campos
#
# O mesmo CRUD da janela, agora com TRÊS campos, um deles inteiro. Pode partir
# do seu ex03 ou do seu ex04.
#
# Pet                 nome, especie, idade e id=None. O __init__ recusa nome
#                     vazio, espécie vazia e idade negativa, com
#                     raise ValueError e uma mensagem para cada caso.
#                     __str__: Thor (cachorro), 3 anos
#                     (com 1 ano pode ficar "1 anos": aqui não precisa
#                     tratar o singular)
#                     to_params devolve os três valores, na ordem das colunas.
# RepositorioPets     tabela pets (id, nome TEXT NOT NULL, especie TEXT NOT
#                     NULL, idade INTEGER NOT NULL), com salvar, listar (em
#                     ordem de nome), atualizar e remover. Atenção ao
#                     UPDATE: três colunas no SET e o id por último.
# PetShop(tk.Tk)      título "Pet shop". Campos Nome, Espécie e Idade, uma
#                     linha do grid para cada um (o resto da janela desce
#                     uma linha). A idade é convertida com int() dentro do
#                     try, como os minutos do ex03.
# JanelaEdicao        título "Editar pet", com os três campos preenchidos.
#
# No fim do arquivo, abra a janela com o banco ao lado do arquivo:
#   repo = RepositorioPets(Path(__file__).parent / "ex05.db")
#   app = PetShop(repo)
#   app.mainloop()
# Depois, faça cada teste na janela, na ordem (nome, espécie e idade):
#   1. Thor, cachorro e 3; Mia, gato e 1
#      -> a lista mostra Mia (gato), 1 anos e Thor (cachorro), 3 anos
#   2. Bidu, cachorro e dois
#      -> Erro: invalid literal for int() with base 10: 'dois'
#   3. Bidu, cachorro e -1
#      -> Erro: e a frase do seu raise; a lista não muda
#   4. Bidu, cachorro e 5
#      -> 3 pets, em ordem de nome: Bidu, Mia, Thor
#   5. Marque a Mia e clique em Editar. Troque a idade por 2 e clique em Salvar.
#      -> a janela Editar pet abre com Mia, gato e 1 nos três campos;
#      no Salvar, ela fecha, Atualizado: Mia, e a lista mostra
#      Mia (gato), 2 anos
#   6. Marque o Thor, clique em Excluir e responda Sim.
#      -> Excluído: Thor
#   7. Feche a janela no X e rode de novo.
#      -> Bidu e Mia continuam lá, com a Mia de 2 anos
# Para começar do zero, feche a janela e apague o arquivo ex05.db.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   o molde ................. aula 18, slide 31  https://poo.leoad.com.br/aulas/aula-18/#s31
#   o UPDATE pelo id ........ aula 18, slide 6  https://poo.leoad.com.br/aulas/aula-18/#s6
#   a janela preenchida ..... aula 18, slide 13  https://poo.leoad.com.br/aulas/aula-18/#s13
#   int() de texto .......... aula 16, slide 37  https://poo.leoad.com.br/aulas/aula-16/#s37
#   testar clicando ......... aula 18, slide 27  https://poo.leoad.com.br/aulas/aula-18/#s27

import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-18. O nome tem que ser ex05.py.
#    (O arquivo ex05.db que o programa cria não precisa ser enviado.)
# ============================================================


class Pet:

    def __init__(self, nome, especie, idade, id=None):
        if nome == "":
            raise ValueError("o nome não pode ficar vazio")
        if especie == "":
            raise ValueError("a espécie não pode ficar vazia")
        if idade < 0:
            raise ValueError("a idade não pode ser negativa")
        self.id = id
        self.nome = nome
        self.especie = especie
        self.idade = idade

    @classmethod
    def from_row(cls, linha):
        id, nome, especie, idade = linha
        return cls(nome, especie, idade, id)

    def to_params(self):
        return (self.nome, self.especie, self.idade)

    def __str__(self):
        return f"{self.nome} ({self.especie}), {self.idade} anos"


class RepositorioPets:

    def __init__(self, caminho):
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS pets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    especie TEXT NOT NULL,
                    idade INTEGER NOT NULL
                )
            """)

    def salvar(self, pet):
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO pets (nome, especie, idade) VALUES (?, ?, ?)",
                pet.to_params(),
            )
            pet.id = cursor.lastrowid

    def listar(self):
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, nome, especie, idade FROM pets ORDER BY nome"
            ).fetchall()
        return [Pet.from_row(linha) for linha in linhas]

    def atualizar(self, pet):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute(
                "UPDATE pets SET nome = ?, especie = ?, idade = ? WHERE id = ?",
                (pet.nome, pet.especie, pet.idade, pet.id),
            )

    def remover(self, id):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM pets WHERE id = ?", (id,))


class PetShop(tk.Tk):

    def __init__(self, repo):
        super().__init__()
        self.title("Pet shop")
        self.repo = repo
        self.pets = []

        self.rotulo_nome = tk.Label(self, text="Nome:")
        self.rotulo_nome.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_nome = tk.Entry(self, width=25)
        self.campo_nome.grid(row=0, column=1, padx=8, pady=4)

        self.rotulo_especie = tk.Label(self, text="Espécie:")
        self.rotulo_especie.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_especie = tk.Entry(self, width=25)
        self.campo_especie.grid(row=1, column=1, padx=8, pady=4)

        self.rotulo_idade = tk.Label(self, text="Idade:")
        self.rotulo_idade.grid(row=2, column=0, sticky="e", padx=8, pady=4)
        self.campo_idade = tk.Entry(self, width=25)
        self.campo_idade.grid(row=2, column=1, padx=8, pady=4)

        self.botao_adicionar = tk.Button(self, text="Adicionar", command=self.adicionar)
        self.botao_adicionar.grid(row=3, column=0, columnspan=2, pady=4)

        self.lista = tk.Listbox(self, width=40, height=8)
        self.lista.grid(row=4, column=0, columnspan=2, padx=8, pady=8)

        self.botao_editar = tk.Button(self, text="Editar", command=self.editar)
        self.botao_editar.grid(row=5, column=0, pady=4)
        self.botao_excluir = tk.Button(self, text="Excluir", command=self.excluir)
        self.botao_excluir.grid(row=5, column=1, pady=4)

        self.status = tk.Label(self, text="")
        self.status.grid(row=6, column=0, columnspan=2, pady=4)

        self.atualizar_lista()

    def atualizar_lista(self):
        self.pets = self.repo.listar()
        self.lista.delete(0, tk.END)
        for pet in self.pets:
            self.lista.insert(tk.END, str(pet))

    def selecionado(self):
        selecao = self.lista.curselection()
        if not selecao:
            return None
        return self.pets[selecao[0]]

    def adicionar(self):
        try:
            nome = self.campo_nome.get().strip()
            especie = self.campo_especie.get().strip()
            idade = int(self.campo_idade.get())
            pet = Pet(nome, especie, idade)
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.repo.salvar(pet)
        self.campo_nome.delete(0, tk.END)
        self.campo_especie.delete(0, tk.END)
        self.campo_idade.delete(0, tk.END)
        self.atualizar_lista()
        self.status.config(text=f"Cadastrado: {pet.nome}")

    def excluir(self):
        pet = self.selecionado()
        if pet is None:
            self.status.config(text="Selecione um pet na lista")
            return
        if not messagebox.askyesno("Excluir", f"Excluir {pet.nome}?"):
            return
        self.repo.remover(pet.id)
        self.atualizar_lista()
        self.status.config(text=f"Excluído: {pet.nome}")

    def editar(self):
        pet = self.selecionado()
        if pet is None:
            self.status.config(text="Selecione um pet na lista")
            return
        JanelaEdicao(self, pet)


class JanelaEdicao(tk.Toplevel):

    def __init__(self, app, pet):
        super().__init__(app)
        self.title("Editar pet")
        self.app = app
        self.pet = pet

        self.rotulo_nome = tk.Label(self, text="Nome:")
        self.rotulo_nome.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_nome = tk.Entry(self, width=25)
        self.campo_nome.grid(row=0, column=1, padx=8, pady=4)

        self.rotulo_especie = tk.Label(self, text="Espécie:")
        self.rotulo_especie.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_especie = tk.Entry(self, width=25)
        self.campo_especie.grid(row=1, column=1, padx=8, pady=4)

        self.rotulo_idade = tk.Label(self, text="Idade:")
        self.rotulo_idade.grid(row=2, column=0, sticky="e", padx=8, pady=4)
        self.campo_idade = tk.Entry(self, width=25)
        self.campo_idade.grid(row=2, column=1, padx=8, pady=4)

        self.botao_salvar = tk.Button(self, text="Salvar", command=self.salvar)
        self.botao_salvar.grid(row=3, column=0, columnspan=2, pady=4)

        self.status = tk.Label(self, text="")
        self.status.grid(row=4, column=0, columnspan=2, pady=4)

        self.campo_nome.insert(0, pet.nome)
        self.campo_especie.insert(0, pet.especie)
        self.campo_idade.insert(0, pet.idade)

    def salvar(self):
        try:
            nome = self.campo_nome.get().strip()
            especie = self.campo_especie.get().strip()
            idade = int(self.campo_idade.get())
            novo = Pet(nome, especie, idade, self.pet.id)
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.app.repo.atualizar(novo)
        self.app.atualizar_lista()
        self.app.status.config(text=f"Atualizado: {novo.nome}")
        self.destroy()


repo = RepositorioPets(Path(__file__).parent / "ex05.db")
app = PetShop(repo)
app.mainloop()
