# Aula 20 · Exercício 04 (revisão para a 2ª VA): as minhas assinaturas
#
# A Assinatura e o RepositorioAssinaturas estão prontos: não mexa neles.
# Escreva as duas janelas.
#
# 1. App, a janela principal (herda de tk.Tk):
#    - o __init__ recebe repo: chama o super().__init__(), põe o título
#      "Minhas assinaturas", guarda o repo e cria self.assinaturas = [];
#    - os widgets, todos com self. e com .grid(): um rótulo e um campo
#      (Entry) para o nome, um rótulo e um campo para a mensalidade, o
#      botão Adicionar, um Listbox, os botões Editar e Excluir e um
#      rótulo vazio para os avisos (self.status);
#    - a última linha do __init__ chama self.atualizar_lista();
#    - atualizar_lista() relê o banco (self.repo.listar()), guarda em
#      self.assinaturas, apaga as linhas do Listbox e insere o str() de
#      cada assinatura;
#    - selecionado() RETORNA a assinatura da linha marcada, ou None se
#      nada está marcado;
#    - adicionar(): dentro de um try, lê o nome (sem os espaços das
#      pontas), converte a mensalidade com float() e cria a Assinatura.
#      Se der ValueError, mostra "Erro: " e a mensagem no status e para.
#      Se deu certo: salva no repositório, limpa os dois campos,
#      redesenha a lista e mostra "Cadastrada: Netflix" (com o nome);
#    - excluir(): sem nada marcado, mostra "Selecione uma assinatura na
#      lista" e para. Senão, pergunta com
#      messagebox.askyesno("Excluir", "Excluir Netflix?") (com o nome).
#      No não, para. No sim: remove do repositório PELO ID, redesenha a
#      lista e mostra "Excluída: Netflix";
#    - editar(): sem nada marcado, o mesmo aviso. Senão, abre a
#      JanelaEdicao(self, assinatura).
#
# 2. JanelaEdicao, a segunda janela (herda de tk.Toplevel):
#    - o __init__ recebe app e assinatura: chama o super().__init__(app),
#      põe o título "Editar assinatura", guarda os dois e cria os mesmos
#      dois campos, já preenchidos com o nome e a mensalidade, o botão
#      Salvar e um rótulo vazio para os avisos;
#    - salvar(): dentro de um try, lê os campos e cria uma Assinatura
#      nova COM O MESMO ID. Se der ValueError, mostra "Erro: " e a
#      mensagem no aviso DESTA janela e para. Se deu certo: atualiza no
#      repositório da app, redesenha a lista da app, mostra
#      "Atualizada: Netflix" (com o nome) no status da app e fecha esta
#      janela com self.destroy().

import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox


class Assinatura:
    def __init__(self, nome, mensalidade, id=None):
        if nome == "":
            raise ValueError("o nome não pode ficar vazio")
        if mensalidade <= 0:
            raise ValueError("a mensalidade tem que ser maior que zero")
        self.id = id
        self.nome = nome
        self.mensalidade = mensalidade

    @classmethod
    def from_row(cls, linha):
        id, nome, mensalidade = linha
        return cls(nome, mensalidade, id)

    def to_params(self):
        return (self.nome, self.mensalidade)

    def __str__(self):
        return f"{self.nome}: R$ {self.mensalidade:.2f}"


class RepositorioAssinaturas:
    def __init__(self, caminho):
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS assinaturas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    mensalidade REAL NOT NULL
                )
            """)

    def salvar(self, assinatura):
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO assinaturas (nome, mensalidade) VALUES (?, ?)",
                assinatura.to_params(),
            )
            assinatura.id = cursor.lastrowid

    def listar(self):
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, nome, mensalidade FROM assinaturas ORDER BY nome"
            ).fetchall()
        return [Assinatura.from_row(linha) for linha in linhas]

    def atualizar(self, assinatura):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute(
                "UPDATE assinaturas SET nome = ?, mensalidade = ? WHERE id = ?",
                (assinatura.nome, assinatura.mensalidade, assinatura.id),
            )

    def remover(self, id):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM assinaturas WHERE id = ?", (id,))


class App(tk.Tk):
    def __init__(self, repo):
        super().__init__()
        self.title("Minhas assinaturas")
        self.repo = repo
        self.assinaturas = []

        self.rotulo_nome = tk.Label(self, text="Nome:")
        self.rotulo_nome.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_nome = tk.Entry(self, width=25)
        self.campo_nome.grid(row=0, column=1, padx=8, pady=4)

        self.rotulo_mensalidade = tk.Label(self, text="Mensalidade:")
        self.rotulo_mensalidade.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_mensalidade = tk.Entry(self, width=25)
        self.campo_mensalidade.grid(row=1, column=1, padx=8, pady=4)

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
        self.assinaturas = self.repo.listar()
        self.lista.delete(0, tk.END)
        for assinatura in self.assinaturas:
            self.lista.insert(tk.END, str(assinatura))

    def selecionado(self):
        selecao = self.lista.curselection()
        if not selecao:
            return None
        return self.assinaturas[selecao[0]]

    def adicionar(self):
        try:
            nome = self.campo_nome.get().strip()
            mensalidade = float(self.campo_mensalidade.get())
            assinatura = Assinatura(nome, mensalidade)
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.repo.salvar(assinatura)
        self.campo_nome.delete(0, tk.END)
        self.campo_mensalidade.delete(0, tk.END)
        self.atualizar_lista()
        self.status.config(text=f"Cadastrada: {assinatura.nome}")

    def excluir(self):
        assinatura = self.selecionado()
        if assinatura is None:
            self.status.config(text="Selecione uma assinatura na lista")
            return
        if not messagebox.askyesno("Excluir", f"Excluir {assinatura.nome}?"):
            return
        self.repo.remover(assinatura.id)
        self.atualizar_lista()
        self.status.config(text=f"Excluída: {assinatura.nome}")

    def editar(self):
        assinatura = self.selecionado()
        if assinatura is None:
            self.status.config(text="Selecione uma assinatura na lista")
            return
        JanelaEdicao(self, assinatura)


class JanelaEdicao(tk.Toplevel):
    def __init__(self, app, assinatura):
        super().__init__(app)
        self.title("Editar assinatura")
        self.app = app
        self.assinatura = assinatura

        self.rotulo_nome = tk.Label(self, text="Nome:")
        self.rotulo_nome.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_nome = tk.Entry(self, width=25)
        self.campo_nome.grid(row=0, column=1, padx=8, pady=4)

        self.rotulo_mensalidade = tk.Label(self, text="Mensalidade:")
        self.rotulo_mensalidade.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_mensalidade = tk.Entry(self, width=25)
        self.campo_mensalidade.grid(row=1, column=1, padx=8, pady=4)

        self.botao_salvar = tk.Button(self, text="Salvar", command=self.salvar)
        self.botao_salvar.grid(row=2, column=0, columnspan=2, pady=4)

        self.status = tk.Label(self, text="")
        self.status.grid(row=3, column=0, columnspan=2, pady=4)

        self.campo_nome.insert(0, assinatura.nome)
        self.campo_mensalidade.insert(0, assinatura.mensalidade)

    def salvar(self):
        try:
            nome = self.campo_nome.get().strip()
            mensalidade = float(self.campo_mensalidade.get())
            nova = Assinatura(nome, mensalidade, self.assinatura.id)
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.app.repo.atualizar(nova)
        self.app.atualizar_lista()
        self.app.status.config(text=f"Atualizada: {nova.nome}")
        self.destroy()


# ===== ABRIR A JANELA (não altere estas linhas) =====
repo = RepositorioAssinaturas(Path(__file__).parent / "ex04.db")
app = App(repo)
app.mainloop()

# ===== TESTE NA JANELA =====
# A janela abre vazia. Rode e faça cada teste, na ordem (nome e mensalidade):
#   1. nome vazio e 20; depois Netflix e 44,90 (com vírgula); depois Netflix e 0
#      -> Erro: o nome não pode ficar vazio
#      -> Erro: could not convert string to float: '44,90'
#      -> Erro: a mensalidade tem que ser maior que zero
#   2. Spotify e 23.9, depois Netflix e 44.9
#      -> Cadastrada: Netflix, os campos ficam vazios, e a lista mostra
#         Netflix: R$ 44.90 e Spotify: R$ 23.90
#   3. Clique em Editar sem marcar nada; depois, em Excluir sem marcar nada.
#      -> Selecione uma assinatura na lista, nas duas vezes
#   4. Marque o Spotify e clique em Editar.
#      -> abre a janela Editar assinatura, com Spotify e 23.9 nos campos
#   5. Na janela de edição, troque a mensalidade por 0 e clique em Salvar;
#      depois, troque por 27.9 e clique em Salvar.
#      -> com 0: Erro: a mensalidade tem que ser maior que zero, e a janela
#         de edição continua aberta
#      -> com 27.9: a janela de edição fecha, Atualizada: Spotify, e a
#         lista mostra Netflix: R$ 44.90 e Spotify: R$ 27.90 (duas linhas)
#   6. Marque a Netflix, clique em Excluir e responda Não; depois, Sim.
#      -> a pergunta é Excluir Netflix?; no Não, nada muda;
#         no Sim, Excluída: Netflix, e fica só Spotify: R$ 27.90
#   7. Feche a janela no X e rode de novo.
#      -> a janela abre com Spotify: R$ 27.90
# Para começar do zero, feche a janela e apague o arquivo ex04.db, que o
# programa cria ao lado deste arquivo.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-20. O nome tem que ser ex04.py.
#    (O arquivo ex04.db que o programa cria não precisa ser enviado.)
# ============================================================
