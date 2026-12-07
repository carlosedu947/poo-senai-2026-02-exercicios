# Aula 17 · Exercício 04 (casa, OBRIGATÓRIO): a lista de convidados
#
# Escreva a classe Convidados(tk.Tk), com o título "Convidados" e
# self.convidados nascendo como uma lista vazia, e esta janela: um Entry
# (self.campo), um botão Adicionar, um Listbox (self.lista), um botão
# Excluir, um Label (self.contador) que mostra quantos são, por exemplo:
# 3 convidados, e um Label de aviso (self.status).
#
# atualizar_lista()  apaga o Listbox, insere cada convidado, na mesma ordem
#                    da lista, e atualiza o self.contador.
# adicionar()        lê o nome sem os espaços das pontas. Vazio não entra.
#                    Coloca na lista, limpa o campo e chama
#                    self.atualizar_lista().
# excluir()          sem nenhuma linha marcada, mostra "Marque um nome" no
#                    self.status e para. Senão, pergunta com
#                    messagebox.askyesno("Excluir", "Excluir Ana?") (com o
#                    nome marcado). Se for não, para. Se for sim: tira o nome
#                    da lista com del e chama self.atualizar_lista().
#
# No fim do arquivo, crie o app e abra a janela: app = Convidados() e, na
# linha de baixo, app.mainloop(). Depois, faça cada teste na janela:
#   1. Adicione Ana, Bruno e Carla, um de cada vez.
#      -> 3 linhas, na ordem, 3 convidados, e o campo limpa a cada clique
#   2. Digite só espaços e clique em Adicionar   -> nada muda
#   3. Clique em Excluir sem marcar nada          -> Marque um nome
#   4. Marque o Bruno, clique em Excluir e responda Não
#      -> nada muda: continuam os 3
#   5. Marque o Bruno de novo, clique em Excluir e responda Sim
#      -> ficam Ana e Carla, e 2 convidados
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
#   o molde ................ aula 17, slide 12  https://poo.leoad.com.br/aulas/aula-17/#s12
#   nada marcado ........... aula 17, slide 8  https://poo.leoad.com.br/aulas/aula-17/#s8
#   excluir com pergunta ... aula 17, slide 22  https://poo.leoad.com.br/aulas/aula-17/#s22
#   esqueceu de apagar ..... aula 17, slide 14  https://poo.leoad.com.br/aulas/aula-17/#s14
#   testar clicando ........ aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk
from tkinter import messagebox

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-17. O nome tem que ser ex04.py.
# ============================================================


class Convidados(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Convidados")
        self.convidados = []

        self.campo = tk.Entry(self)
        self.campo.pack()

        tk.Button(self, text="Adicionar", command=self.adicionar).pack()

        self.lista = tk.Listbox(self)
        self.lista.pack()

        tk.Button(self, text="Excluir", command=self.excluir).pack()

        self.contador = tk.Label(self, text="0 convidados")
        self.contador.pack()

        self.status = tk.Label(self, text="")
        self.status.pack()

    def atualizar_lista(self):
        self.lista.delete(0, tk.END)
        for nome in self.convidados:
            self.lista.insert(tk.END, nome)
        total = len(self.convidados)
        texto = "1 convidado" if total == 1 else f"{total} convidados"
        self.contador.config(text=texto)

    def adicionar(self):
        nome = self.campo.get().strip()
        if not nome:
            return
        self.convidados.append(nome)
        self.campo.delete(0, tk.END)
        self.atualizar_lista()

    def excluir(self):
        marcados = self.lista.curselection()
        if not marcados:
            self.status.config(text="Marque um nome")
            return
        indice = marcados[0]
        nome = self.convidados[indice]
        if not messagebox.askyesno("Excluir", f"Excluir {nome}?"):
            return
        del self.convidados[indice]
        self.atualizar_lista()


app = Convidados()
app.mainloop()
