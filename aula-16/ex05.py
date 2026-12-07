# Aula 16 · Exercício 05 (casa, OBRIGATÓRIO): agenda de contatos
#
# 1. Crie a classe Contato, com nome e telefone, que se defende sozinha:
# - setter do nome: tira os espaços das pontas; se ficar vazio,
# raise ValueError("O nome não pode ficar vazio.")
# - setter do telefone: tira os espaços das pontas; se ficar com menos de
# 8 caracteres, raise ValueError("O telefone precisa de pelo menos 8 caracteres.")
# - __str__: Ana (62 99999-0000)
# 2. Crie a classe App, uma janela com o título "Agenda", com dois campos
# (self.campo_nome e self.campo_telefone), um botão "Salvar" que chama
# self.salvar, um rótulo self.status e um rótulo self.total, que começa
# com o texto "Contatos: 0". A App guarda os contatos em self.contatos.
# 3. O salvar() cria o Contato num try/except ValueError as erro:
# - se o Contato recusar, mostra a mensagem dele em vermelho;
# - se der certo, coloca na lista, mostra "Salvo: Ana (62 99999-0000)"
# em verde, atualiza o total ("Contatos: 1") e limpa os dois campos.
#
# No fim do arquivo, crie o app e abra a janela: app = App() e, na linha
# de baixo, app.mainloop(). Depois, faça cada teste na janela:
# 1. Ana e 62 99999-0000 -> Salvo: Ana (62 99999-0000) (em verde),
# Contatos: 1, e os dois campos ficam vazios
# 2. nome vazio e 62 98888-1111 -> O nome não pode ficar vazio. (em vermelho),
# e o total continua em Contatos: 1
# 3. Bia e 1234 -> O telefone precisa de pelo menos 8 caracteres. (em vermelho)
# 4. Bia e 62 98888-1111 -> Salvo: Bia (62 98888-1111), e Contatos: 2
# Clicou e nada aconteceu? Olhe o terminal: o erro do clique aparece lá.
#
# SE TRAVAR, REVEJA:
# duas recusas ........... aula 16, slide 41 https://poo.leoad.com.br/aulas/aula-16/#s41
# o objeto que se defende . aula 16, slide 39 https://poo.leoad.com.br/aulas/aula-16/#s39
# except ... as erro ..... aula 04, slide 15 https://poo.leoad.com.br/aulas/aula-04/#s15
# setter que recusa ...... aula 04, slide 19 https://poo.leoad.com.br/aulas/aula-04/#s19
# testar clicando ....... aula 16, slide 29 https://poo.leoad.com.br/aulas/aula-16/#s29

import tkinter as tk


class Contato:
    """Um contato da agenda. O objeto se defende sozinho nos setters."""

    def __init__(self, nome, telefone):
        self.nome = nome
        self.telefone = telefone

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        valor = valor.strip()
        if not valor:
            raise ValueError("O nome não pode ficar vazio.")
        self._nome = valor

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, valor):
        valor = valor.strip()
        if len(valor) < 8:
            raise ValueError("O telefone precisa de pelo menos 8 caracteres.")
        self._telefone = valor

    def __str__(self):
        return f"{self.nome} ({self.telefone})"


class App(tk.Tk):
    """Janela da agenda de contatos."""

    def __init__(self):
        super().__init__()
        self.title("Agenda")
        self.contatos = []

        self.rotulo_nome = tk.Label(self, text="Nome:")
        self.rotulo_nome.grid(row=0, column=0, sticky="e", padx=8, pady=4)
        self.campo_nome = tk.Entry(self, width=25)
        self.campo_nome.grid(row=0, column=1, padx=8, pady=4)

        self.rotulo_telefone = tk.Label(self, text="Telefone:")
        self.rotulo_telefone.grid(row=1, column=0, sticky="e", padx=8, pady=4)
        self.campo_telefone = tk.Entry(self, width=25)
        self.campo_telefone.grid(row=1, column=1, padx=8, pady=4)

        self.botao = tk.Button(self, text="Salvar", command=self.salvar)
        self.botao.grid(row=2, column=0, columnspan=2, pady=4)

        self.status = tk.Label(self, text="")
        self.status.grid(row=3, column=0, columnspan=2, pady=4)

        self.total = tk.Label(self, text="Contatos: 0")
        self.total.grid(row=4, column=0, columnspan=2, pady=4)

    def salvar(self):
        """Tenta criar o Contato e mostra na janela o que aconteceu."""
        try:
            contato = Contato(self.campo_nome.get(), self.campo_telefone.get())
        except ValueError as erro:
            self.status.config(text=str(erro), fg="red")
            return

        self.contatos.append(contato)
        self.status.config(text=f"Salvo: {contato}", fg="green")
        self.total.config(text=f"Contatos: {len(self.contatos)}")
        self.campo_nome.delete(0, tk.END)
        self.campo_telefone.delete(0, tk.END)


app = App()
app.mainloop()

# ============================================================
# PARA ENTREGAR
# 1. Faça os testes na janela. Deu erro? Entregue mesmo assim: vale a tentativa.
# 2. Envie este arquivo para a pasta aula-16. O nome tem que ser ex05.py.
# ============================================================
