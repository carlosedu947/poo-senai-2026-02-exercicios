# Aula 19 · Exercício 05 (casa, OBRIGATÓRIO): as docstrings do seu projeto
#
# Traga para este arquivo as classes do MODELO do seu Projeto 2: a classe
# mãe (a abstrata) e as filhas. Ainda não começou o Projeto 2? Use as
# classes do seu Projeto 1. Cada um da dupla faz o seu arquivo.
#
# 1. Escreva a docstring do arquivo: uma linha, logo abaixo destes
#    comentários, dizendo qual é o tema do projeto.
# 2. Escreva uma docstring em TODA classe e em TODO método, com as suas
#    palavras, começando pelo verbo: Retorna, Cria, Guarda...
#    Lembre: a filha não recebe a docstring da mãe, e o método reescrito
#    na filha precisa da sua.
# 3. Use uma docstring de várias linhas (resumo, linha em branco, detalhes)
#    no método mais importante: o que recebe, o que retorna e que erro
#    levanta.
# 4. No fim do arquivo, cole a sua função sem_docstring do ex03 e mostre
#    com print:
#      - a docstring do arquivo, com print(__doc__);
#      - que sem_docstring devolve [] para a lista com todas as classes e
#        todos os métodos;
#      - um objeto de cada filha, criado e mostrado com print.
#
# Depois é só levar as docstrings de volta para o app.py do projeto.
#
# SE TRAVAR, REVEJA:
#   docstring ................ aula 19, slide 5  https://poo.leoad.com.br/aulas/aula-19/#s5
#   várias linhas ............ aula 19, slide 9  https://poo.leoad.com.br/aulas/aula-19/#s9
#   docstring na herança ..... aula 19, slide 11  https://poo.leoad.com.br/aulas/aula-19/#s11


from abc import ABC, abstractmethod


class Quarto(ABC):

    def __init__(self, numero, diaria_base):
        self.numero = numero
        self.diaria_base = diaria_base

    @property
    def numero(self):
        return self._numero

    @numero.setter
    def numero(self, valor):
        if valor <= 0:
            raise ValueError("O número do quarto deve ser maior que zero.")
        self._numero = valor

    @property
    def diaria_base(self):
        return self._diaria_base

    @diaria_base.setter
    def diaria_base(self, valor):
        if valor <= 0:
            raise ValueError("A diária base deve ser maior que zero.")
        self._diaria_base = valor

    @abstractmethod
    def calcular_diaria(self, noites):
        pass 
    def __str__(self):
        return (f"Quarto {self.numero} ({type(self).__name__}) "
                f"- diária base R$ {self.diaria_base:.2f}")

    def __repr__(self):
        return f"{type(self).__name__}({self.numero}, {self.diaria_base})"

    def to_params(self):
        return (self.tipo, self.numero, self.diaria_base, None, None)

    @classmethod
    def from_row(cls, linha):
        _, _, _, _, _, numero, diaria_base, _, _, _ = linha
        return cls(numero, diaria_base)


class QuartoSimples(Quarto):

    tipo = "simples"

    def calcular_diaria(self, noites):
        return round(self.diaria_base * noites, 2)


class QuartoSuite(Quarto):

    tipo = "suite"

    adcional_hidromassagem = 40.0

    def __init__(self, numero, diaria_base, hidromassagem):
        super().__init__(numero, diaria_base)
        self.hidromassagem = hidromassagem

    def calcular_diaria(self, noites):
        valor_noite = self.diaria_base
        if self.hidromassagem:
            valor_noite += self.adcional_hidromassagem
        return round(valor_noite * noites, 2)

    def __str__(self):
        extra = "sim" if self.hidromassagem else "não"
        return super().__str__() + f" | hidromassagem: {extra}"

    def to_params(self):
        return (self.tipo, self.numero, self.diaria_base, 1 if self.hidromassagem else 0, None)

    @classmethod
    def from_row(cls, linha):
        _, _, _, _, _, numero, diaria_base, hidromassagem, _, _ = linha
        return cls(numero, diaria_base, bool(hidromassagem))


class QuartoLuxo(Quarto):

    tipo = "luxo"

    def __init__(self, numero, diaria_base, taxa_servico):
        super().__init__(numero, diaria_base)
        self.taxa_servico = taxa_servico

    def calcular_diaria(self, noites):
        return round(self.diaria_base * noites * (1 + self.taxa_servico), 2)

    def __str__(self):
        return super().__str__() + f" | taxa de serviço: {self.taxa_servico:.0%}"

    def to_params(self):
        return (self.tipo, self.numero, self.diaria_base, None, self.taxa_servico)

    @classmethod
    def from_row(cls, linha):
        _, _, _, _, _, numero, diaria_base, _, taxa_servico, _ = linha
        return cls(numero, diaria_base, taxa_servico)


def sem_docstring(itens):
    faltando = []
    for item in itens:
        if item.__doc__ is None:
            faltando.append(item.__name__)
    return faltando


print(__doc__)

minhas = [Quarto, Quarto.__init__, Quarto.numero, Quarto.diaria_base,
          Quarto.calcular_diaria, Quarto.__str__, Quarto.__repr__,
          Quarto.to_params, Quarto.from_row,
          QuartoSimples, QuartoSimples.calcular_diaria,
          QuartoSuite, QuartoSuite.__init__, QuartoSuite.calcular_diaria,
          QuartoSuite.__str__, QuartoSuite.to_params, QuartoSuite.from_row,
          QuartoLuxo, QuartoLuxo.__init__, QuartoLuxo.calcular_diaria,
          QuartoLuxo.__str__, QuartoLuxo.to_params, QuartoLuxo.from_row,
          sem_docstring]

print(sem_docstring(minhas))

print(QuartoSimples(101, 150))
print(QuartoSuite(201, 300, True))
print(QuartoLuxo(301, 500, 0.1))


# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-19. O nome tem que ser ex05.py.
# ============================================================
# SAÍDA:
# Sistema de reservas de uma pousada.
# []
# Quarto 101 (QuartoSimples) - diária base R$ 150.00
# Quarto 201 (QuartoSuite) - diária base R$ 300.00 | hidromassagem: sim
# Quarto 301 (QuartoLuxo) - diária base R$ 500.00 | taxa de serviço: 10%
