# Aula 19 · Exercício 04 (casa, OBRIGATÓRIO): documente a locadora
#
# O código abaixo já funciona, mas não tem nenhuma docstring.
# 1. Escreva uma docstring em TODA classe e em TODO método, com as suas
#    palavras. Comece pelo verbo: Retorna, Cria, Guarda, Procura...
#    O buscar levanta um erro: diga qual na docstring dele.
# 2. Use uma docstring de várias linhas (resumo, linha em branco, detalhes)
#    em pelo menos um método.
# 3. No fim do arquivo, cole a sua função sem_docstring do ex03 e mostre
#    com print que ela devolve [] para a lista com todas as classes e
#    métodos. Mostre também, com print, a docstring da Frota e a do buscar.
#
# Não mexa no código dos métodos.

from abc import ABC, abstractmethod


class VeiculoNaoEncontradoError(Exception):
    pass

class Veiculo(ABC):

    def __init__(self, placa, dias):
        self.placa = placa
        self.dias = dias

    @abstractmethod
    def diaria(self):
        pass

    def aluguel(self):
        return self.diaria() * self.dias

    def __str__(self):
        return f"{self.placa}: {self.dias} dias, R$ {self.aluguel():.2f}"


class Carro(Veiculo):
    pass

    def diaria(self):
        return 120


class Moto(Veiculo):

    def diaria(self):
        return 70


class Frota:

    def __init__(self):
        self.veiculos = {}

    def adicionar(self, veiculo):
        self.veiculos[veiculo.placa] = veiculo

    def buscar(self, placa):
        if placa not in self.veiculos:
            raise VeiculoNaoEncontradoError(f"placa {placa} não encontrada")
        return self.veiculos[placa]

    def faturamento(self):
        total = 0
        for veiculo in self.veiculos.values():
            total = total + veiculo.aluguel()
        return total


def sem_docstring(itens):
    faltando = []
    for item in itens:
        if item.__doc__ is None:
            faltando.append(item.__name__)
    return faltando


minhas = [VeiculoNaoEncontradoError, Veiculo, Veiculo.__init__, Veiculo.diaria,
          Veiculo.aluguel, Veiculo.__str__, Carro, Carro.diaria, Moto, Moto.diaria,
          Frota, Frota.__init__, Frota.adicionar, Frota.buscar, Frota.faturamento,
          sem_docstring]

print(sem_docstring(minhas))
print(Frota.__doc__)
print(Frota.buscar.__doc__)


# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-19. O nome tem que ser ex04.py.
# ============================================================
# SAÍDA:
# []
# Guarda os veículos da locadora num dicionário, pela placa.
# Retorna o veículo com esta placa.
#
#         Recebe: a placa (um texto, como "ABC1D23").
#         Retorna: o objeto do veículo encontrado.
#         Erro: VeiculoNaoEncontradoError se a placa não estiver na frota.
#
