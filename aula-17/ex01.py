# Aula 17 · Exercício 01 (sala): a playlist
#
# A janela já está montada no __init__. Faltam os dois métodos:
#
# atualizar_lista()  apaga tudo o que está no Listbox (self.lista) e insere
#                    de novo cada música de self.musicas, na mesma ordem.
#                    Depois, muda o texto do self.contador para "3 músicas"
#                    (com o número de músicas da lista).
# adicionar()        lê o texto do self.campo, sem os espaços das pontas.
#                    Se ficar vazio, não faz nada. Senão, coloca na lista
#                    self.musicas, limpa o campo e chama self.atualizar_lista().
#
# O botão Adicionar já chama self.adicionar (está no __init__).
#
# SE TRAVAR, REVEJA:
#   Listbox ................ aula 17, slide 4  https://poo.leoad.com.br/aulas/aula-17/#s4
#   a lista manda .......... aula 17, slide 11  https://poo.leoad.com.br/aulas/aula-17/#s11
#   o molde ................ aula 17, slide 12  https://poo.leoad.com.br/aulas/aula-17/#s12
#   esqueceu de apagar ..... aula 17, slide 14  https://poo.leoad.com.br/aulas/aula-17/#s14
#   esqueceu de redesenhar . aula 17, slide 15  https://poo.leoad.com.br/aulas/aula-17/#s15
#   testar clicando ........ aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk


class Playlist(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Playlist")
        self.musicas = []

        self.campo = tk.Entry(self, width=30)
        self.campo.grid(row=0, column=0, padx=8, pady=8)
        self.botao_adicionar = tk.Button(self, text="Adicionar", command=self.adicionar)
        self.botao_adicionar.grid(row=0, column=1, padx=8, pady=8)
        self.lista = tk.Listbox(self, width=40, height=8)
        self.lista.grid(row=1, column=0, columnspan=2, padx=8, pady=8)
        self.contador = tk.Label(self, text="0 músicas")
        self.contador.grid(row=2, column=0, columnspan=2, pady=4)

    def atualizar_lista(self):
        self.lista.delete(0, tk.END)          
        for musica in self.musicas:            
            self.lista.insert(tk.END, musica)
            self.contador.config(text=f"{len(self.musicas)} músicas")   


    def adicionar(self):
        musica = self.campo.get().strip()      
        if not musica:                         
            return
        self.musicas.append(musica)            
        self.campo.delete(0, tk.END)           
        self.atualizar_lista()                 

# ===== ABRIR A JANELA (não altere estas linhas) =====
app = Playlist()
app.mainloop()

# ===== TESTE NA JANELA =====
# Rode e faça cada teste, na ordem, com a mesma janela aberta:
#   1. Digite Evidências e clique em Adicionar. Depois, digite
#        Garota de Ipanema   com espaços antes e depois, e clique de novo.
#      -> duas linhas, Evidências e Garota de Ipanema (sem os espaços),
#         o contador diz 2 músicas, e o campo fica vazio
#   2. Digite só espaços e clique em Adicionar.
#      -> nada muda: continua 2 músicas
#   3. Adicione Asa Branca e, depois, Aquarela.
#      -> 4 linhas, na ordem em que você digitou, nenhuma repetida,
#         e o contador diz 4 músicas
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
# Feche a janela no X para o programa terminar.

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-17. O nome tem que ser ex01.py.
# ============================================================
