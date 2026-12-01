# Aula 16 · Exercício 03 (sala): as minhas notas de filmes
#
# Um app para guardar a nota que você dá a cada filme que assistiu.
# A classe Filme já está pronta: ela mesma recusa título vazio e nota fora de
# 0 a 10, com raise ValueError. Leia antes de começar.
# Na App, falta:
# 1. No __init__, criar self.botao: um Button com o texto "Salvar", na
#    linha 2, ocupando as duas colunas, que chama self.salvar no clique.
# 2. Escrever o método salvar():
#    - converta a nota com float(), num try/except ValueError. Se não der,
#      mostre "A nota tem que ser um número, como 7.5" em vermelho e pare;
#    - crie o Filme num try/except ValueError as erro. Se o Filme recusar,
#      mostre a mensagem dele, str(erro), em vermelho e pare;
#    - deu certo: coloque o filme na lista self.filmes, mostre em verde
#      "Salvo: Duna (8.5). Total: 1" (o texto do filme vem do __str__; o total
#      é o tamanho da lista) e limpe os dois campos com delete(0, tk.END).
#    Quando der erro, os campos ficam como estão, para a pessoa corrigir.
#
# SE TRAVAR, REVEJA:
#   duas recusas ........... aula 16, slide 41  https://poo.leoad.com.br/aulas/aula-16/#s41
#   o objeto decide ........ aula 16, slide 44  https://poo.leoad.com.br/aulas/aula-16/#s44
#   o objeto que se defende . aula 16, slide 39  https://poo.leoad.com.br/aulas/aula-16/#s39
#   float() no try ......... aula 16, slide 35  https://poo.leoad.com.br/aulas/aula-16/#s35
#   except ... as erro ..... aula 04, slide 15  https://poo.leoad.com.br/aulas/aula-04/#s15
#   setter que recusa ...... aula 04, slide 19  https://poo.leoad.com.br/aulas/aula-04/#s19

import tkinter as tk


class Filme:
    def __init__(self, titulo, nota):
        self.titulo = titulo
        self.nota = nota

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        if valor.strip() == "":
            raise ValueError("O título não pode ficar vazio.")
        self._titulo = valor.strip()

    @property
    def nota(self):
        return self._nota

    @nota.setter
    def nota(self, valor):
        if valor < 0 or valor > 10:
            raise ValueError("A nota vai de 0 a 10.")
        self._nota = valor

    def __str__(self):
        return f"{self.titulo} ({self.nota:.1f})"


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Minhas notas de filmes")
        self.filmes = []
        self.rotulo_titulo = tk.Label(self, text="Filme:")
        self.rotulo_titulo.grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.campo_titulo = tk.Entry(self, width=20)
        self.campo_titulo.grid(row=0, column=1, padx=5, pady=5)
        self.rotulo_nota = tk.Label(self, text="Nota:")
        self.rotulo_nota.grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.campo_nota = tk.Entry(self, width=20)
        self.campo_nota.grid(row=1, column=1, padx=5, pady=5)

        self.botao = tk.Button(
            self,
            text="Salvar",
            command=self.salvar
        )
        self.botao.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

        self.status = tk.Label(self, text="")
        self.status.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

    def salvar(self):
        try:
            nota = float(self.campo_nota.get())

        except ValueError:
            self.status.config(
                text="A nota tem que ser um número, como 7.5",
                fg="red"
            )
            return

        try:
            filme = Filme(self.campo_titulo.get(), nota)

        except ValueError as erro:
            self.status.config(
                text=str(erro),
                fg="red"
            )
            return

        self.filmes.append(filme)

        self.status.config(
            text=f"Salvo: {filme}. Total: {len(self.filmes)}",
            fg="green"
        )

        self.campo_titulo.delete(0, tk.END)
        self.campo_nota.delete(0, tk.END)


# ===== ABRIR A JANELA (não altere estas linhas) =====
app = App()
app.mainloop()

# ===== TESTE NA JANELA =====
# Rode e faça cada teste (filme e nota -> o que aparece).
# Apague os campos antes de cada um, se ainda tiverem texto.
#   1. Duna e 8.5          -> Salvo: Duna (8.5). Total: 1   (em verde),
#                           e os dois campos ficam vazios
#   2. Shrek e sete        -> A nota tem que ser um número, como 7.5   (em vermelho),
#                           e o Shrek continua no campo
#   3. Barbie e 11         -> A nota vai de 0 a 10.   (em vermelho)
#   4. só espaços e 6      -> O título não pode ficar vazio.   (em vermelho)
#   5. Toy Story e 10      -> Salvo: Toy Story (10.0). Total: 2   (em verde)
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
# Feche a janela no X para o programa terminar.

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-16. O nome tem que ser ex03.py.
# ============================================================
