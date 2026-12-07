# Aula 16 · Exercício 04 (casa, OBRIGATÓRIO): calculadora de IMC
#
# Crie a classe App, uma janela (herda de tk.Tk), com o título "IMC".
# Com grid, monte:
# - um Label "Peso (kg):" e o Entry self.campo_peso, na linha 0;
# - um Label "Altura (m):" e o Entry self.campo_altura, na linha 1;
# - self.botao, um Button "Calcular" que chama self.calcular, na linha 2;
# - self.resultado, um Label que nasce vazio, na linha 3.
# O método calcular():
# - converte peso e altura com float(), num try/except ValueError. Se não
# der, mostra em vermelho: Digite números, como 70.5 e 1.75
# - se a altura for 0 ou menos, mostra em vermelho:
# A altura tem que ser maior que zero.
# - senão, calcula peso / (altura * altura) e mostra em verde, com :.1f:
# IMC: 22.9 (é o que sai com peso 70 e altura 1.75)
#
# No fim do arquivo, crie o app e abra a janela: app = App() e, na linha
# de baixo, app.mainloop(). Depois, faça cada teste na janela:
# 1. peso 70 e altura 1.75 -> IMC: 22.9 (em verde)
# 2. peso 70 e altura 0 -> A altura tem que ser maior que zero. (em vermelho)
# 3. peso setenta e altura 1.75 -> Digite números, como 70.5 e 1.75 (em vermelho)
# 4. peso 70 e altura 1,75 -> Digite números, como 70.5 e 1.75 (em vermelho)
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
# float() no try ......... aula 16, slide 35 https://poo.leoad.com.br/aulas/aula-16/#s35
# .config() .............. aula 16, slide 23 https://poo.leoad.com.br/aulas/aula-16/#s23
# App(tk.Tk) ............. aula 16, slide 4 https://poo.leoad.com.br/aulas/aula-16/#s4
# testar clicando ....... aula 16, slide 29 https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk


class App(tk.Tk):
    """Janela da calculadora de IMC."""

    def __init__(self):
        super().__init__()
        self.title("IMC")

        self.rotulo_peso = tk.Label(self, text="Peso (kg):")
        self.rotulo_peso.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_peso = tk.Entry(self, width=25)
        self.campo_peso.grid(row=0, column=1, padx=8, pady=4)

        self.rotulo_altura = tk.Label(self, text="Altura (m):")
        self.rotulo_altura.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_altura = tk.Entry(self, width=25)
        self.campo_altura.grid(row=1, column=1, padx=8, pady=4)

        self.botao = tk.Button(self, text="Calcular", command=self.calcular)
        self.botao.grid(row=2, column=0, columnspan=2, pady=4)

        self.resultado = tk.Label(self, text="")
        self.resultado.grid(row=3, column=0, columnspan=2, pady=4)

    def calcular(self):
        """Lê peso e altura, calcula o IMC e mostra o resultado na janela."""
        try:
            peso = float(self.campo_peso.get())
            altura = float(self.campo_altura.get())
        except ValueError:
            self.resultado.config(text="Digite números, como 70.5 e 1.75", fg="red")
            return

        if altura <= 0:
            self.resultado.config(text="A altura tem que ser maior que zero.", fg="red")
            return

        imc = peso / (altura * altura)
        self.resultado.config(text=f"IMC: {imc:.1f}", fg="green")


app = App()
app.mainloop()

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-16. O nome tem que ser ex04.py.
# ============================================================
