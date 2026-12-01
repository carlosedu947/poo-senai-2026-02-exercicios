# Aula 16 · Exercício 02 (sala): rachar a conta
#
# A pizza de sexta chegou e ninguém quer fazer conta. A janela já tem os campos e o rótulo do resultado. Falta:
# 1. No __init__, criar self.botao: um Button com o texto "Calcular", na
#    linha 2, ocupando as duas colunas, que chama self.calcular no clique.
# 2. Escrever o método calcular():
#    - converta o valor com float() e as pessoas com int(), dentro de um
#      try/except ValueError. Se não der para converter, mostre
#      "Digite números, como 90.50 e 3" em vermelho e pare (return);
#    - se as pessoas forem menos de 1, mostre "Precisa de pelo menos 1 pessoa."
#      em vermelho e pare;
#    - senão, mostre quanto cada um paga, com :.2f, em verde:
#      "Cada um paga R$ 30.00"
#
# SE TRAVAR, REVEJA:
#   float() no try ......... aula 16, slide 35  https://poo.leoad.com.br/aulas/aula-16/#s35
#   int() de texto ......... aula 16, slide 37  https://poo.leoad.com.br/aulas/aula-16/#s37
#   command sem parênteses . aula 16, slide 22  https://poo.leoad.com.br/aulas/aula-16/#s22
#   .config() .............. aula 16, slide 23  https://poo.leoad.com.br/aulas/aula-16/#s23
#   testar clicando ....... aula 16, slide 29  https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rachar a conta")
        self.rotulo_valor = tk.Label(self, text="Valor da conta:")
        self.rotulo_valor.grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.campo_valor = tk.Entry(self, width=10)
        self.campo_valor.grid(row=0, column=1, padx=5, pady=5)
        self.rotulo_pessoas = tk.Label(self, text="Pessoas:")
        self.rotulo_pessoas.grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.campo_pessoas = tk.Entry(self, width=10)
        self.campo_pessoas.grid(row=1, column=1, padx=5, pady=5)

        self.botao = tk.Button(
            self,
            text="Calcular",
            command=self.calcular
        )
        self.botao.grid(row=2, column=0, columnspan=2, padx=5, pady=5)
        self.resultado = tk.Label(self, text="")
        self.resultado.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

    def calcular(self):
        try:
            valor = float(self.campo_valor.get())
            pessoas = int(self.campo_pessoas.get())

        except ValueError:
            self.resultado.config(
                text="Digite números, como 90.50 e 3",
                fg="red"
            )
            return

        if pessoas < 1:
            self.resultado.config(
                text="Precisa de pelo menos 1 pessoa.",
                fg="red"
            )
            return

        resultado = valor / pessoas

        self.resultado.config(
            text=f"Cada um paga R$ {resultado:.2f}",
            fg="green"
        )

# ===== ABRIR A JANELA (não altere estas linhas) =====
app = App()
app.mainloop()

# ===== TESTE NA JANELA =====
# Rode e faça cada teste (valor e pessoas -> o que aparece).
# Apague os dois campos antes de cada um.
#   1. 80.50 e 2       -> Cada um paga R$ 40.25   (em verde)
#   2. 90,50 e 2       -> Digite números, como 90.50 e 3   (em vermelho)
#   3. 100 e 3         -> Cada um paga R$ 33.33
#   4. 100 e 0         -> Precisa de pelo menos 1 pessoa.   (em vermelho)
#   5. 100 e -2        -> Precisa de pelo menos 1 pessoa.   (em vermelho)
#   6. 60 e 2.5        -> Digite números, como 90.50 e 3   (em vermelho)
#   7. 45 e 1          -> Cada um paga R$ 45.00   (em verde)
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
# Feche a janela no X para o programa terminar.

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-16. O nome tem que ser ex02.py.
# ============================================================
