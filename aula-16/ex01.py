# Aula 16 · Exercício 01 (sala): o check-in do show
#
# A portaria do show quer uma tela de check-in. Complete a classe App. Ela é uma janela: herda de tk.Tk.
# No __init__:
#   - chame super().__init__() e dê à janela o título "Check-in do show";
#   - self.rotulo: um Label com o texto "Seu nome:", na linha 0, coluna 0;
#   - self.campo_nome: um Entry, na linha 0, coluna 1;
#   - self.botao: um Button com o texto "Entrar", na linha 1, ocupando as
#     duas colunas (columnspan=2), que chama o método self.entrar no clique;
#   - self.mensagem: um Label que nasce vazio (text=""), na linha 2,
#     ocupando as duas colunas.
# O método entrar() lê o campo, tira os espaços das pontas com strip() e:
#   - se ficou vazio, mostra "Digite o seu nome." em vermelho (fg="red");
#   - senão, mostra "Entrada liberada: Ana" (com o nome digitado) em verde
#     (fg="green").
# Posicione tudo com grid.
#
# SE TRAVAR, REVEJA:
#   App(tk.Tk) ............. aula 16, slide 4  https://poo.leoad.com.br/aulas/aula-16/#s4
#   grid ................... aula 16, slide 16  https://poo.leoad.com.br/aulas/aula-16/#s16
#   command sem parênteses . aula 16, slide 22  https://poo.leoad.com.br/aulas/aula-16/#s22
#   .config() .............. aula 16, slide 23  https://poo.leoad.com.br/aulas/aula-16/#s23
#   widget com self. ....... aula 16, slide 27  https://poo.leoad.com.br/aulas/aula-16/#s27
#   testar clicando ....... aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk


class App(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Check-in do show")
        self.rotulo = tk.Label(self, text="Seu nome:")
        self.rotulo.grid(row=0, column=0)
        self.campo_nome = tk.Entry(self)
        self.campo_nome.grid(row=0, column=1)

        self.botao = tk.Button(
            self,
            text="Entrar",
            command=self.entrar
        )
        self.botao.grid(row=1, column=0, columnspan=2)

        self.mensagem = tk.Label(self, text="")
        self.mensagem.grid(row=2, column=0, columnspan=2)

    def entrar(self):
        nome = self.campo_nome.get().strip()

        if nome == "":
            self.mensagem.config(
                text="Digite o seu nome.",
                fg="red"
            )
        else:
            self.mensagem.config(
                text=f"Entrada liberada: {nome}",
                fg="green"
            )


# ===== ABRIR A JANELA (não altere estas linhas) =====
app = App()
app.mainloop()

# ===== TESTE NA JANELA =====
# Rode, faça cada teste e confira o que aparece:
#   1. Clique em Entrar com o campo vazio.
#      -> Digite o seu nome.   (em vermelho)
#   2. Digite   Joaquim   com espaços antes e depois, e clique em Entrar.
#      -> Entrada liberada: Joaquim   (em verde, sem os espaços sobrando)
#   3. Olhe o desenho: "Seu nome:" e o campo na mesma linha; o botão Entrar
#      embaixo deles, no meio; a mensagem embaixo do botão, também no meio.
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
# Feche a janela no X para o programa terminar.

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-16. O nome tem que ser ex01.py.
# ============================================================
