# Aula 17 · Exercício 05 (casa, OBRIGATÓRIO): os filmes no banco
#
# Filme               titulo, genero, duracao (em minutos, número inteiro)
#                     e id=None. O __init__ recusa título vazio, gênero vazio
#                     e duração menor ou igual a zero com raise ValueError.
#                     from_row (@classmethod), to_params e
#                     __str__: Central do Brasil (drama), 113 min
# RepositorioFilmes   recebe o caminho do banco e guarda em self.caminho. O
#                     __init__ cria a tabela filmes (id, titulo, genero,
#                     duracao). salvar(filme) guarda o lastrowid no filme.id.
#                     listar() devolve a lista de Filme em ordem de duração,
#                     do mais curto ao mais longo (ORDER BY duracao).
#                     Cada método abre o banco com with sqlite3.connect.
# Cinemateca(tk.Tk)   recebe o repositório no __init__ e guarda em self.repo.
#                     Três Entry (título, gênero e duração), um botão
#                     Adicionar, um Listbox, um Label com a soma das
#                     durações, por exemplo: Total: 262 min, e um Label de
#                     status.
#   atualizar_lista() relê os filmes do banco, redesenha o Listbox e o total.
#                     O __init__ termina chamando self.atualizar_lista().
#   adicionar()       converte a duração com int e cria o Filme dentro de um
#                     try. ValueError vira "Erro: ..." no status. Deu certo:
#                     salva, limpa os três campos e chama
#                     self.atualizar_lista().
#
# No fim do arquivo, abra a janela com o banco ao lado do arquivo:
#   repo = RepositorioFilmes(Path(__file__).parent / "ex05.db")
#   app = Cinemateca(repo)
#   app.mainloop()
# Depois, faça cada teste na janela (título, gênero e duração):
#   1. Duna: Parte Dois, ficção e 166
#      -> a lista mostra Duna: Parte Dois (ficção), 166 min, e Total: 166 min
#   2. Divertida Mente 2, animação e 96
#      -> o Divertida Mente 2 vem primeiro (é o mais curto), e Total: 262 min
#   3. Matrix, ficção e 1h30
#      -> Erro: invalid literal for int() with base 10: '1h30'
#   4. Matrix, gênero vazio e 136
#      -> Erro: e a frase do seu raise; a lista não muda
#   5. Feche a janela no X e rode de novo
#      -> os dois filmes continuam lá, e Total: 262 min
# Para começar do zero, feche a janela e apague o arquivo ex05.db.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   App(repo) .............. aula 17, slide 29  https://poo.leoad.com.br/aulas/aula-17/#s29
#   adicionar e excluir .... aula 17, slide 30  https://poo.leoad.com.br/aulas/aula-17/#s30
#   o banco guarda ......... aula 17, slide 33  https://poo.leoad.com.br/aulas/aula-17/#s33
#   from_row e to_params ... aula 14, slide 18  https://poo.leoad.com.br/aulas/aula-14/#s18
#   int() de texto ......... aula 16, slide 37  https://poo.leoad.com.br/aulas/aula-16/#s37

import sqlite3
import tkinter as tk
from pathlib import Path

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-17. O nome tem que ser ex05.py.
#    (O arquivo ex05.db que o programa cria não precisa ser enviado.)
# ============================================================


class Filme:

    def __init__(self, titulo, genero, duracao, id=None):
        titulo = titulo.strip()
        genero = genero.strip()
        if not titulo:
            raise ValueError("O título não pode ser vazio.")
        if not genero:
            raise ValueError("O gênero não pode ser vazio.")
        if duracao <= 0:
            raise ValueError("A duração deve ser maior que zero.")
        self.titulo = titulo
        self.genero = genero
        self.duracao = duracao
        self.id = id

    @classmethod
    def from_row(cls, row):
        id_, titulo, genero, duracao = row
        return cls(titulo, genero, duracao, id=id_)

    def to_params(self):
        return (self.titulo, self.genero, self.duracao)

    def __str__(self):
        return f"{self.titulo} ({self.genero}), {self.duracao} min"


class RepositorioFilmes:

    def __init__(self, caminho):
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute(
                "CREATE TABLE IF NOT EXISTS filmes ("
                "id INTEGER PRIMARY KEY AUTOINCREMENT, "
                "titulo TEXT NOT NULL, "
                "genero TEXT NOT NULL, "
                "duracao INTEGER NOT NULL)"
            )

    def salvar(self, filme):
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO filmes (titulo, genero, duracao) VALUES (?, ?, ?)",
                filme.to_params(),
            )
            filme.id = cursor.lastrowid

    def listar(self):
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, titulo, genero, duracao FROM filmes ORDER BY duracao"
            ).fetchall()
        return [Filme.from_row(linha) for linha in linhas]


class Cinemateca(tk.Tk):

    def __init__(self, repo):
        super().__init__()
        self.title("Cinemateca")
        self.repo = repo

        self.campo_titulo = tk.Entry(self)
        self.campo_titulo.pack()
        self.campo_genero = tk.Entry(self)
        self.campo_genero.pack()
        self.campo_duracao = tk.Entry(self)
        self.campo_duracao.pack()

        tk.Button(self, text="Adicionar", command=self.adicionar).pack()

        self.lista = tk.Listbox(self)
        self.lista.pack()

        self.total = tk.Label(self, text="Total: 0 min")
        self.total.pack()

        self.status = tk.Label(self, text="")
        self.status.pack()

        self.atualizar_lista()

    def atualizar_lista(self):
        filmes = self.repo.listar()
        self.lista.delete(0, tk.END)
        for filme in filmes:
            self.lista.insert(tk.END, str(filme))
        total = sum(filme.duracao for filme in filmes)
        self.total.config(text=f"Total: {total} min")

    def adicionar(self):
        try:
            duracao = int(self.campo_duracao.get())
            filme = Filme(
                self.campo_titulo.get(),
                self.campo_genero.get(),
                duracao,
            )
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.repo.salvar(filme)
        self.campo_titulo.delete(0, tk.END)
        self.campo_genero.delete(0, tk.END)
        self.campo_duracao.delete(0, tk.END)
        self.atualizar_lista()


repo = RepositorioFilmes(Path(__file__).parent / "ex05.db")
app = Cinemateca(repo)
app.mainloop()
