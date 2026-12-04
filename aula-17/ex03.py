# Aula 17 · Exercício 03 (sala): excluir da agenda, com confirmação
#
# O Contato, o RepositorioContatos e a janela Agenda estão prontos, inclusive
# o atualizar_lista(). Faltam os dois métodos:
#
# selecionado()  RETORNA o objeto Contato da linha marcada no Listbox
#                (o índice da tela leva ao objeto em self.contatos).
#                Se nenhuma linha estiver marcada, RETORNA None.
# excluir()      usa self.selecionado(). Se for None, mostra no self.status
#                "Selecione um contato na lista" e para. Senão, pergunta com
#                messagebox.askyesno("Excluir", "Excluir Ana?") (com o nome
#                do contato). Se a resposta for não, para sem mudar nada.
#                Se for sim, remove do repositório PELO ID do contato, chama
#                self.atualizar_lista() e mostra "Excluído: Ana" no self.status.
#
# SE TRAVAR, REVEJA:
#   linha marcada .......... aula 17, slide 7  https://poo.leoad.com.br/aulas/aula-17/#s7
#   nada marcado ........... aula 17, slide 8  https://poo.leoad.com.br/aulas/aula-17/#s8
#   excluir com pergunta ... aula 17, slide 22  https://poo.leoad.com.br/aulas/aula-17/#s22
#   índice × id ............ aula 17, slide 34  https://poo.leoad.com.br/aulas/aula-17/#s34
#   o banco guarda ......... aula 17, slide 33  https://poo.leoad.com.br/aulas/aula-17/#s33

import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox


class Contato:
    def __init__(self, nome, telefone, id=None):
        self.id = id
        self.nome = nome
        self.telefone = telefone

    @classmethod
    def from_row(cls, linha):
        id, nome, telefone = linha
        return cls(nome, telefone, id)

    def to_params(self):
        return (self.nome, self.telefone)

    def __str__(self):
        return f"{self.nome} ({self.telefone})"


class RepositorioContatos:
    def __init__(self, caminho):
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS contatos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    telefone TEXT NOT NULL
                )
            """)

    def salvar(self, contato):
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO contatos (nome, telefone) VALUES (?, ?)",
                contato.to_params(),
            )
            contato.id = cursor.lastrowid

    def listar(self):
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, nome, telefone FROM contatos ORDER BY nome"
            ).fetchall()
        return [Contato.from_row(linha) for linha in linhas]

    def remover(self, id):
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM contatos WHERE id = ?", (id,))


class Agenda(tk.Tk):
    def __init__(self, repo):
        super().__init__()
        self.title("Agenda")
        self.repo = repo
        self.contatos = []

        self.lista = tk.Listbox(self, width=40, height=8)
        self.lista.grid(row=0, column=0, padx=8, pady=8)
        self.botao_excluir = tk.Button(self, text="Excluir", command=self.excluir)
        self.botao_excluir.grid(row=1, column=0, pady=4)
        self.status = tk.Label(self, text="")
        self.status.grid(row=2, column=0, pady=4)
        self.atualizar_lista()

    def atualizar_lista(self):
        self.contatos = self.repo.listar()
        self.lista.delete(0, tk.END)
        for contato in self.contatos:
            self.lista.insert(tk.END, str(contato))

    def selecionado(self):

        selecao = self.lista.curselection()
        if not selecao:
            return None
        return self.contatos[selecao[0]]  
    
    def excluir(self):
        selecao = self.lista.curselection()
        if not selecao:
            self.status.config(text="Selecione o contato")
            return
        contato = self.contatos[selecao[0]]          
        if not messagebox.askyesno("Excluir", f"Excluir {contato.nome}?"):
            return
        self.repo.remover(contato.id)                
        self.atualizar_lista()
        self.status.config(text=f"Deletar: {contato.nome}")

# ===== ABRIR A JANELA (não altere estas linhas) =====
repo = RepositorioContatos(Path(__file__).parent / "ex03.db")
if len(repo.listar()) == 0:                        # banco vazio: 3 contatos para testar
    repo.salvar(Contato("Carla", "99999-0003"))    # id 1
    repo.salvar(Contato("Ana", "99999-0001"))      # id 2
    repo.salvar(Contato("Bruno", "99999-0002"))    # id 3
app = Agenda(repo)
app.mainloop()

# ===== TESTE NA JANELA =====
# A janela abre com Ana, Bruno e Carla, em ordem de nome. A Carla está na
# linha 2 da tela, mas o id dela é 1. Rode e faça cada teste, na ordem:
#   1. Clique em Excluir sem marcar nada.
#      -> Selecione um contato na lista
#   2. Marque a Carla, clique em Excluir e responda Não.
#      -> a pergunta é Excluir Carla?, e nada muda: os 3 continuam
#   3. Marque a Carla de novo, clique em Excluir e responda Sim.
#      -> Excluído: Carla, e ficam Ana e Bruno
#   4. Feche a janela no X e rode de novo.
#      -> a janela abre com Ana e Bruno: a Carla saiu do banco
# Para recomeçar com os 3 contatos, feche a janela e apague o arquivo ex03.db
# da pasta aula-17.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-17. O nome tem que ser ex03.py.
#    (O arquivo ex03.db que o programa cria não precisa ser enviado.)
# ============================================================
