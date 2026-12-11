# Aula 19 · Exercício 02 (sala): as docstrings do Acervo
#
# O código já funciona. Escreva as docstrings, com exatamente estes textos.
#
# Em LivroNaoEncontradoError (a docstring pode ficar no lugar do pass):
#   O código pedido não está no acervo.
#
# Na classe Acervo:
#   Guarda os livros da biblioteca num dicionário, pelo código.
#
# No adicionar, uma docstring de 4 linhas (a 2ª linha fica em branco):
#   Guarda o título no código dado.
#
#   Recebe: o código (um texto, como "L01") e o título.
#   Se o código já existir, troca o título.
#
# No buscar, uma docstring de 5 linhas (a 2ª linha fica em branco):
#   Retorna o título do livro com este código.
#
#   Recebe: o código (um texto, como "L01").
#   Retorna: o título, um texto.
#   Erro: LivroNaoEncontradoError se o código não existir.
#
# As linhas de baixo ficam alinhadas com as aspas de cima.
#
# SE TRAVAR, REVEJA:
#   docstring ........ aula 19, slide 5  https://poo.leoad.com.br/aulas/aula-19/#s5
#   várias linhas .... aula 19, slide 9  https://poo.leoad.com.br/aulas/aula-19/#s9


class LivroNaoEncontradoError(Exception):
    """Procurar livros não encontrados"""


class Acervo:
    """Guardar livros na biblioteca pelo código"""

    def __init__(self):
        self.livros = {}

    def adicionar(self, codigo, titulo):
        """Guarda o titulo no codigo inserido
        
        Quando o codigo (A Branca de Neve - NL002)
        for informado já entra automaticamente o titulo, 
        Se o codigo ja existeir no banco,
        substitui."""
        self.livros[codigo] = titulo

    def buscar(self, codigo):
        """Retorna o titulo do livro com este código
        
        Recebe: (Informado,T004)
        Retorna: Cronos, Informado
        Caso o código não exista no Sistema
        Erro: LivroNaoEncontradoError se o código não existir."""
        if codigo not in self.livros:
            raise LivroNaoEncontradoError(f"livro {codigo} não encontrado")
        return self.livros[codigo]


# ===== TESTE (não altere estas linhas) =====
acervo = Acervo()
acervo.adicionar("L01", "Vidas Secas")
acervo.adicionar("L02", "Capitães da Areia")
print(acervo.buscar("L02"))            # Capitães da Areia

try:
    acervo.buscar("L99")
except LivroNaoEncontradoError as erro:
    print(f"Erro: {erro}")             # Erro: livro L99 não encontrado

print(LivroNaoEncontradoError.__doc__)    # O código pedido não está no acervo.
print(Acervo.__doc__)                     # Guarda os livros da biblioteca num dicionário, pelo código.

linhas = Acervo.buscar.__doc__.strip().split("\n")
linhas_adicionar = Acervo.adicionar.__doc__.strip().split("\n")
print(linhas[0])                       # Retorna o título do livro com este código.
print(linhas[1] == "")                 # True
print(linhas[-1])                      # Erro: LivroNaoEncontradoError se o código não existir.
print(linhas_adicionar[2])             # Recebe: o código (um texto, como "L01") e o título.
print(len(linhas), len(linhas_adicionar))    # 5 4

# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-19. O nome tem que ser ex02.py.
# ============================================================
# SAÍDA:
# Capitães da Areia
# Erro: livro L99 não encontrado
# Procurar livros não encontrados
# Guardar livros na biblioteca pelo código
# Retorna o titulo do livro com este código
# True
# Erro: LivroNaoEncontradoError se o código não existir.
# Quando o codigo (A Branca de Neve - NL002)6 6
