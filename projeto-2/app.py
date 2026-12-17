"""Pousada: reservas de quartos com banco SQLite e janela Tkinter."""
import sqlite3
import sys
import tkinter as tk
from abc import ABC, abstractmethod
from pathlib import Path
from tkinter import messagebox

if getattr(sys, "frozen", False):          # True só quando roda como executável
    PASTA = Path(sys.executable).parent    # a pasta onde está o .exe
else:
    PASTA = Path(__file__).parent          # a pasta do app.py

BANCO = PASTA / "pousada.db"


# ===== 1. O MODELO =====

class ReservaNaoEncontradaError(Exception):
    """Erro de quando a reserva não está mais no banco."""

    def __init__(self, codigo):
        """Monta a mensagem do erro com o código da reserva procurada."""
        super().__init__(f"Reserva {codigo} não encontrada.")


class Quarto(ABC):
    """Um quarto da pousada. Classe abstrata: cada tipo calcula a sua diária."""

    def __init__(self, numero, diaria_base):
        """Cria o quarto. Os dois valores passam pelos setters, que validam."""
        self.numero = numero
        self.diaria_base = diaria_base

    @property
    def numero(self):
        """Retorna o número do quarto. O setter recusa zero ou negativo com ValueError."""
        return self._numero

    @numero.setter
    def numero(self, valor):
        if valor <= 0:
            raise ValueError("O número do quarto deve ser maior que zero.")
        self._numero = valor

    @property
    def diaria_base(self):
        """Retorna a diária base. O setter recusa zero ou negativo com ValueError."""
        return self._diaria_base

    @diaria_base.setter
    def diaria_base(self, valor):
        if valor <= 0:
            raise ValueError("A diária base deve ser maior que zero.")
        self._diaria_base = valor

    @abstractmethod
    def calcular_diaria(self, noites):
        """Retorna o valor da estadia inteira, em reais. Cada filha faz a sua conta."""
        pass

    def __str__(self):
        """Retorna o texto do quarto, como Quarto 101 (simples) - diária base R$ 150.00."""
        return f"Quarto {self.numero} ({self.tipo}) - diária base R$ {self.diaria_base:.2f}"

    def __repr__(self):
        """Retorna o texto do quarto para quem programa."""
        return f"{type(self).__name__}({self.numero}, {self.diaria_base})"

    def to_params(self):
        """Retorna a tupla (tipo, numero, diaria_base, hidromassagem, taxa_servico).

        Os dois últimos são None, que vira NULL no banco. A filha que tem
        um desses dados reescreve este método.
        """
        return (self.tipo, self.numero, self.diaria_base, None, None)

    @classmethod
    def from_row(cls, linha):
        """Retorna um quarto desta classe, montado com uma linha da tabela reservas."""
        id, codigo, nome, telefone, tipo, numero, diaria_base, hidromassagem, taxa_servico, noites = linha
        return cls(numero, diaria_base)


class QuartoSimples(Quarto):
    """O quarto simples: cobra só a diária base."""

    tipo = "simples"

    def calcular_diaria(self, noites):
        """Retorna a diária base vezes as noites."""
        return round(self.diaria_base * noites, 2)


class QuartoSuite(Quarto):
    """A suíte: com hidromassagem, cada noite custa R$ 40 a mais."""

    tipo = "suite"
    adicional_hidromassagem = 40.0

    def __init__(self, numero, diaria_base, hidromassagem):
        """Cria a suíte. A hidromassagem é True ou False."""
        super().__init__(numero, diaria_base)
        self.hidromassagem = hidromassagem

    def calcular_diaria(self, noites):
        """Retorna o valor das noites, com o adicional se tiver hidromassagem."""
        valor_noite = self.diaria_base
        if self.hidromassagem:
            valor_noite += self.adicional_hidromassagem
        return round(valor_noite * noites, 2)

    def __str__(self):
        """Retorna o texto do quarto e diz se tem hidromassagem."""
        extra = "sim" if self.hidromassagem else "não"
        return super().__str__() + f" | hidromassagem: {extra}"

    def to_params(self):
        """Retorna a tupla do quarto com a hidromassagem como 1 ou 0."""
        return (self.tipo, self.numero, self.diaria_base, 1 if self.hidromassagem else 0, None)

    @classmethod
    def from_row(cls, linha):
        """Retorna a suíte montada com uma linha da tabela reservas."""
        id, codigo, nome, telefone, tipo, numero, diaria_base, hidromassagem, taxa_servico, noites = linha
        return cls(numero, diaria_base, bool(hidromassagem))


class QuartoLuxo(Quarto):
    """O quarto de luxo: cobra uma taxa de serviço sobre o total."""

    tipo = "luxo"

    def __init__(self, numero, diaria_base, taxa_servico):
        """Cria o quarto de luxo. A taxa 0.10 quer dizer 10%."""
        super().__init__(numero, diaria_base)
        self.taxa_servico = taxa_servico

    def calcular_diaria(self, noites):
        """Retorna o valor das noites mais a taxa de serviço."""
        return round(self.diaria_base * noites * (1 + self.taxa_servico), 2)

    def __str__(self):
        """Retorna o texto do quarto com a taxa em porcentagem."""
        return super().__str__() + f" | taxa de serviço: {self.taxa_servico:.0%}"

    def to_params(self):
        """Retorna a tupla do quarto com a taxa de serviço no fim."""
        return (self.tipo, self.numero, self.diaria_base, None, self.taxa_servico)

    @classmethod
    def from_row(cls, linha):
        """Retorna o quarto de luxo montado com uma linha da tabela reservas."""
        id, codigo, nome, telefone, tipo, numero, diaria_base, hidromassagem, taxa_servico, noites = linha
        return cls(numero, diaria_base, taxa_servico)


TIPOS = {"simples": QuartoSimples, "suite": QuartoSuite, "luxo": QuartoLuxo}    # texto -> CLASSE


def criar_quarto(linha):
    """Retorna o quarto da classe certa para uma linha do banco.

    Recebe: a linha inteira da tabela reservas. O tipo está em linha[4].
    Erro: ValueError se o tipo não estiver no dicionário TIPOS.
    """
    tipo = linha[4]
    if tipo not in TIPOS:
        raise ValueError(f"tipo desconhecido: {tipo}")
    return TIPOS[tipo].from_row(linha)


class Hospede:
    """A pessoa que faz a reserva."""

    def __init__(self, nome, telefone):
        """Cria o hóspede. O nome passa pelo setter, que valida."""
        self.nome = nome
        self.telefone = telefone

    @property
    def nome(self):
        """Retorna o nome. O setter recusa nome vazio com ValueError."""
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not valor.strip():
            raise ValueError("O nome do hóspede não pode ser vazio.")
        self._nome = valor.strip()

    def __str__(self):
        """Retorna o texto do hóspede, como Hóspede: Ana (tel. 62 1111)."""
        return f"Hóspede: {self.nome} (tel. {self.telefone})"

    def __repr__(self):
        """Retorna o texto do hóspede para quem programa."""
        return f"Hospede({self.nome!r}, {self.telefone!r})"


class Reserva:
    """Uma reserva: junta um hóspede, um quarto e as noites."""

    def __init__(self, codigo, hospede, quarto, noites, id=None):
        """Cria a reserva. O id fica None até o banco gerar um."""
        self.id = id
        self.codigo = codigo
        self.hospede = hospede
        self.quarto = quarto
        self.noites = noites

    @property
    def noites(self):
        """Retorna as noites. O setter recusa zero ou negativo com ValueError."""
        return self._noites

    @noites.setter
    def noites(self, valor):
        if valor <= 0:
            raise ValueError("O número de noites deve ser maior que zero.")
        self._noites = valor

    def valor_total(self):
        """Retorna o valor da reserva. Quem faz a conta é o quarto."""
        return self.quarto.calcular_diaria(self.noites)

    def to_params(self):
        """Retorna a tupla com todas as colunas menos o id, na ordem dos ? do INSERT."""
        return (self.codigo, self.hospede.nome, self.hospede.telefone) + self.quarto.to_params() + (self.noites,)

    @classmethod
    def from_row(cls, linha):
        """Retorna a reserva montada com uma linha do banco, com o hóspede e o quarto."""
        id, codigo, nome, telefone, tipo, numero, diaria_base, hidromassagem, taxa_servico, noites = linha
        return cls(codigo, Hospede(nome, telefone), criar_quarto(linha), noites, id)

    def __str__(self):
        """Retorna o texto que aparece na lista da janela."""
        return (f"Reserva #{self.codigo} | {self.hospede.nome} | "
                f"Quarto {self.quarto.numero} ({self.quarto.tipo}) | "
                f"{self.noites} noite(s) | R$ {self.valor_total():.2f}")

    def __repr__(self):
        """Retorna o texto da reserva para quem programa."""
        return f"Reserva({self.codigo}, {self.hospede!r}, {self.quarto!r}, {self.noites})"


# ===== 2. O REPOSITÓRIO =====

class RepositorioReservas:
    """Guarda as reservas na tabela reservas do banco. Só esta classe sabe SQL."""

    def __init__(self, caminho):
        """Guarda o caminho do banco e cria a tabela, se ainda não existir."""
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS reservas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    codigo INTEGER NOT NULL UNIQUE,
                    hospede_nome TEXT NOT NULL,
                    hospede_telefone TEXT,
                    tipo TEXT NOT NULL,
                    numero INTEGER NOT NULL,
                    diaria_base REAL NOT NULL,
                    hidromassagem INTEGER,
                    taxa_servico REAL,
                    noites INTEGER NOT NULL
                )
            """)

    def salvar(self, reserva):
        """Grava uma reserva nova. Depois, reserva.id tem o id gerado pelo banco.

        Recebe: um objeto Reserva.
        Erro: ValueError se já existir uma reserva com o mesmo código.
        """
        try:
            with sqlite3.connect(self.caminho) as conexao:
                cursor = conexao.execute(
                    "INSERT INTO reservas (codigo, hospede_nome, hospede_telefone, tipo, numero, "
                    "diaria_base, hidromassagem, taxa_servico, noites) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    reserva.to_params(),
                )
                reserva.id = cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError(f"Já existe uma reserva com o código {reserva.codigo}.")

    def listar(self):
        """Retorna a lista de objetos Reserva, em ordem de código."""
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, codigo, hospede_nome, hospede_telefone, tipo, numero, diaria_base, "
                "hidromassagem, taxa_servico, noites FROM reservas ORDER BY codigo"
            ).fetchall()
        return [Reserva.from_row(linha) for linha in linhas]

    def atualizar(self, reserva):
        """Troca os dados da reserva que tem o id de reserva.id.

        Recebe: um objeto Reserva com o id de uma reserva que já está no banco.
        Erro: ReservaNaoEncontradaError se ela já tiver sido excluída e
        ValueError se o código novo for de outra reserva.
        """
        try:
            with sqlite3.connect(self.caminho) as conexao:
                cursor = conexao.execute(
                    "UPDATE reservas SET codigo = ?, hospede_nome = ?, hospede_telefone = ?, tipo = ?, "
                    "numero = ?, diaria_base = ?, hidromassagem = ?, taxa_servico = ?, noites = ? WHERE id = ?",
                    reserva.to_params() + (reserva.id,),
                )
        except sqlite3.IntegrityError:
            raise ValueError(f"Já existe uma reserva com o código {reserva.codigo}.")
        if cursor.rowcount == 0:
            raise ReservaNaoEncontradaError(reserva.codigo)

    def remover(self, id):
        """Apaga a reserva com este id. Recebe o id (um número), não o objeto."""
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM reservas WHERE id = ?", (id,))


# ===== 3. A JANELA =====

def criar_campo(janela, linha, texto):
    """Cria um rótulo e um campo nesta linha da janela. Retorna o campo."""
    rotulo = tk.Label(janela, text=texto)
    rotulo.grid(row=linha, column=0, sticky="e", padx=8, pady=4)
    campo = tk.Entry(janela, width=30)
    campo.grid(row=linha, column=1, columnspan=2, sticky="w", padx=8, pady=4)
    return campo


def ler_numero(campo, nome, converter):
    """Retorna o número digitado no campo. Aceita vírgula ou ponto.

    Recebe: o campo, o nome dele para o aviso e a função int ou float.
    Erro: ValueError, com o nome do campo, se o texto não for um número.
    """
    try:
        return converter(campo.get().strip().replace(",", "."))
    except ValueError:
        raise ValueError(f"valor inválido no campo {nome}")


def montar_reserva(janela, tipo, id=None):
    """Retorna a Reserva montada com os campos da janela (a App ou a JanelaEdicao).

    Recebe: a janela, o texto do tipo e o id, se a reserva já está no banco.
    Erro: ValueError se algum valor for inválido.
    """
    codigo = ler_numero(janela.campo_codigo, "Código", int)
    hospede = Hospede(janela.campo_hospede.get(), janela.campo_telefone.get().strip())
    numero = ler_numero(janela.campo_numero, "Nº do quarto", int)
    diaria = ler_numero(janela.campo_diaria, "Diária base", float)
    noites = ler_numero(janela.campo_noites, "Noites", int)
    if tipo == "suite":
        resposta = janela.campo_hidromassagem.get().strip().lower()
        if resposta not in ("s", "n"):
            raise ValueError("responda s ou n no campo Hidromassagem")
        quarto = QuartoSuite(numero, diaria, resposta == "s")
    elif tipo == "luxo":
        quarto = QuartoLuxo(numero, diaria, ler_numero(janela.campo_taxa, "Taxa de serviço", float))
    else:
        quarto = QuartoSimples(numero, diaria)
    return Reserva(codigo, hospede, quarto, noites, id)


class App(tk.Tk):
    """A janela principal: cadastra, lista, edita e exclui reservas."""

    def __init__(self, repo):
        """Monta a janela. Recebe o repositório que ela vai usar."""
        super().__init__()
        self.title("Pousada")
        self.repo = repo
        self.reservas = []                 # os objetos, na ordem das linhas da tela

        self.campo_codigo = criar_campo(self, 0, "Código:")
        self.campo_hospede = criar_campo(self, 1, "Hóspede:")
        self.campo_telefone = criar_campo(self, 2, "Telefone:")
        self.campo_numero = criar_campo(self, 3, "Nº do quarto:")
        self.campo_diaria = criar_campo(self, 4, "Diária base:")
        self.campo_noites = criar_campo(self, 5, "Noites:")
        self.campo_hidromassagem = criar_campo(self, 6, "Hidromassagem, só na suíte (s/n):")
        self.campo_taxa = criar_campo(self, 7, "Taxa de serviço, só no luxo (0.10 = 10%):")

        self.botao_simples = tk.Button(self, text="Adicionar simples", command=self.adicionar_simples)
        self.botao_simples.grid(row=8, column=0, pady=8)
        self.botao_suite = tk.Button(self, text="Adicionar suíte", command=self.adicionar_suite)
        self.botao_suite.grid(row=8, column=1, pady=8)
        self.botao_luxo = tk.Button(self, text="Adicionar luxo", command=self.adicionar_luxo)
        self.botao_luxo.grid(row=8, column=2, pady=8)

        self.lista = tk.Listbox(self, width=75, height=8)
        self.lista.grid(row=9, column=0, columnspan=3, padx=8, pady=8)
        self.total = tk.Label(self, text="")
        self.total.grid(row=10, column=0, columnspan=3, pady=4)

        self.botao_editar = tk.Button(self, text="Editar", command=self.editar)
        self.botao_editar.grid(row=11, column=0, pady=4)
        self.botao_excluir = tk.Button(self, text="Excluir", command=self.excluir)
        self.botao_excluir.grid(row=11, column=2, pady=4)
        self.status = tk.Label(self, text="")
        self.status.grid(row=12, column=0, columnspan=3, pady=4)

        self.atualizar_lista()

    def atualizar_lista(self):
        """Busca as reservas no banco e redesenha a lista e o faturamento."""
        self.reservas = self.repo.listar()
        self.lista.delete(0, tk.END)
        for reserva in self.reservas:
            self.lista.insert(tk.END, str(reserva))
        faturamento = sum(reserva.valor_total() for reserva in self.reservas)
        self.total.config(text=f"Faturamento: R$ {faturamento:.2f}")

    def selecionado(self):
        """Retorna a Reserva da linha marcada, ou None se nada estiver marcado."""
        selecao = self.lista.curselection()
        if not selecao:
            return None
        return self.reservas[selecao[0]]

    def limpar_campos(self):
        """Apaga o texto de todos os campos."""
        for campo in (self.campo_codigo, self.campo_hospede, self.campo_telefone, self.campo_numero,
                      self.campo_diaria, self.campo_noites, self.campo_hidromassagem, self.campo_taxa):
            campo.delete(0, tk.END)

    def adicionar_simples(self):
        """Cadastra a reserva dos campos em um quarto simples."""
        self.adicionar("simples")

    def adicionar_suite(self):
        """Cadastra a reserva dos campos em uma suíte."""
        self.adicionar("suite")

    def adicionar_luxo(self):
        """Cadastra a reserva dos campos em um quarto de luxo."""
        self.adicionar("luxo")

    def adicionar(self, tipo):
        """Cadastra uma reserva deste tipo. Com dado inválido, só mostra o aviso."""
        try:
            reserva = montar_reserva(self, tipo)
            self.repo.salvar(reserva)
        except ValueError as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.limpar_campos()
        self.atualizar_lista()
        self.status.config(text=f"Cadastrada: reserva #{reserva.codigo}")

    def excluir(self):
        """Apaga a reserva marcada, depois de perguntar se é isso mesmo."""
        reserva = self.selecionado()
        if reserva is None:
            self.status.config(text="Selecione uma reserva na lista")
            return
        if not messagebox.askyesno("Excluir", f"Excluir reserva #{reserva.codigo}?"):
            return
        self.repo.remover(reserva.id)
        self.atualizar_lista()
        self.status.config(text=f"Excluída: reserva #{reserva.codigo}")

    def editar(self):
        """Abre a janela de edição com a reserva marcada."""
        reserva = self.selecionado()
        if reserva is None:
            self.status.config(text="Selecione uma reserva na lista")
            return
        JanelaEdicao(self, reserva)        # abre a segunda janela


class JanelaEdicao(tk.Toplevel):
    """A segunda janela: edita uma reserva que já está no banco."""

    def __init__(self, app, reserva):
        """Monta a janela com os campos preenchidos. Recebe a App e a Reserva."""
        super().__init__(app)              # a mãe desta janela é a App
        self.title(f"Editar reserva #{reserva.codigo}")
        self.app = app                     # para chegar ao repositório e à lista
        self.reserva = reserva             # a reserva que está sendo editada
        quarto = reserva.quarto

        self.campo_codigo = criar_campo(self, 0, "Código:")
        self.campo_codigo.insert(0, str(reserva.codigo))
        self.campo_hospede = criar_campo(self, 1, "Hóspede:")
        self.campo_hospede.insert(0, reserva.hospede.nome)
        self.campo_telefone = criar_campo(self, 2, "Telefone:")
        self.campo_telefone.insert(0, reserva.hospede.telefone)
        self.campo_numero = criar_campo(self, 3, "Nº do quarto:")
        self.campo_numero.insert(0, str(quarto.numero))
        self.campo_diaria = criar_campo(self, 4, "Diária base:")
        self.campo_diaria.insert(0, str(quarto.diaria_base))
        self.campo_noites = criar_campo(self, 5, "Noites:")
        self.campo_noites.insert(0, str(reserva.noites))
        if quarto.tipo == "suite":         # só a suíte tem este campo
            self.campo_hidromassagem = criar_campo(self, 6, "Hidromassagem (s/n):")
            self.campo_hidromassagem.insert(0, "s" if quarto.hidromassagem else "n")
        if quarto.tipo == "luxo":          # só o luxo tem este campo
            self.campo_taxa = criar_campo(self, 6, "Taxa de serviço (0.10 = 10%):")
            self.campo_taxa.insert(0, str(quarto.taxa_servico))

        self.botao_salvar = tk.Button(self, text="Salvar", command=self.salvar)
        self.botao_salvar.grid(row=7, column=0, columnspan=3, pady=4)
        self.status = tk.Label(self, text="")
        self.status.grid(row=8, column=0, columnspan=3, pady=4)

    def salvar(self):
        """Grava a edição com o mesmo id, redesenha a lista da App e fecha."""
        try:
            nova = montar_reserva(self, self.reserva.quarto.tipo, self.reserva.id)
            self.app.repo.atualizar(nova)
        except (ValueError, ReservaNaoEncontradaError) as erro:
            self.status.config(text=f"Erro: {erro}")
            return
        self.app.atualizar_lista()
        self.app.status.config(text=f"Atualizada: reserva #{nova.codigo}")
        self.destroy()


if __name__ == "__main__":
    repo = RepositorioReservas(BANCO)
    app = App(repo)
    app.mainloop()
