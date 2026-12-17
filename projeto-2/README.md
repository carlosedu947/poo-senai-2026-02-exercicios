# Pousada Sol Nascente

Projeto 2 de POO com Python · SENAI Goiás · 2026/02

Dupla: Carlos Eduardo e Samuel Hideki

## O que o programa faz

Controla as reservas de uma pousada pequena. A recepção cadastra cada reserva com o hóspede e o quarto, vê quanto ela custa e acompanha o faturamento. As reservas podem ser editadas e excluídas, e continuam guardadas depois que o programa é fechado.

## Como rodar

1. Tenha o Python 3.13 instalado.
2. Baixe a pasta `projeto-2`.
3. No terminal, dentro da pasta, rode: `python app.py`

O banco `pousada.db` nasce sozinho na primeira vez, ao lado do `app.py`.

## As classes

- **Quarto**: um quarto da pousada. Classe abstrata: o método `calcular_diaria()` é abstrato.
- **QuartoSimples**: filha de Quarto. Cobra só a diária base.
- **QuartoSuite**: filha de Quarto. Com hidromassagem, soma 40 reais por noite.
- **QuartoLuxo**: filha de Quarto. Cobra uma taxa de serviço sobre o total.
- **Hospede**: a pessoa que faz a reserva. O nome não pode ser vazio.
- **Reserva**: junta um Hospede, um Quarto e as noites.
- **ReservaNaoEncontradaError**: a exceção própria. Aparece ao salvar a edição de uma reserva que já foi excluída.
- **criar_quarto(linha)**: a fábrica. A coluna `tipo` da linha escolhe a classe no `TIPOS`.
- **RepositorioReservas**: guarda as reservas no banco: `salvar`, `listar`, `atualizar` e `remover`.
- **App**: a janela principal.
- **JanelaEdicao**: a janela que abre no Editar.

## O banco

Tabela `reservas`, uma linha por reserva:

- `id`: número gerado pelo banco
- `codigo`: o código da reserva, que não pode repetir
- `hospede_nome` e `hospede_telefone`: os dados do hóspede
- `tipo`: `simples`, `suite` ou `luxo` (é ele que diz de qual classe o quarto volta)
- `numero` e `diaria_base`: os dados de todo quarto
- `hidromassagem`: 1 ou 0, só na suíte; nos outros tipos fica vazio (NULL)
- `taxa_servico`: só no luxo; nos outros tipos fica vazio (NULL)
- `noites`: quantas noites a reserva tem

## Como testar

1. Rode `python app.py`. A janela abre com a lista vazia e `Faturamento: R$ 0.00`.
2. Código 1, hóspede Ana, telefone 1111, quarto 101, diária base 150, noites 2, botão Adicionar simples. Na lista: `Reserva #1 | Ana | Quarto 101 (simples) | 2 noite(s) | R$ 300.00`, e no aviso `Cadastrada: reserva #1`
3. Código 2, hóspede Bruno, telefone 2222, quarto 201, diária base 200, noites 3, hidromassagem s, botão Adicionar suíte. Na lista: `Reserva #2 | Bruno | Quarto 201 (suite) | 3 noite(s) | R$ 720.00`, e embaixo `Faturamento: R$ 1020.00`
4. Código 3, hóspede Carla, telefone 3333, quarto 301, diária base 300, noites 2, taxa de serviço 0.10, botão Adicionar luxo. Na lista: `Reserva #3 | Carla | Quarto 301 (luxo) | 2 noite(s) | R$ 660.00`, e embaixo `Faturamento: R$ 1680.00`
5. Código 4, hóspede Davi, telefone 4444, quarto 102, diária base 150, noites 0, botão Adicionar simples. Aparece o aviso `Erro: O número de noites deve ser maior que zero.` Nada novo na lista.
6. Sem marcar nada na lista, clique em Excluir. Aparece o aviso `Selecione uma reserva na lista`.
7. Marque a reserva 1 e clique em Editar. Na segunda janela, troque noites para 3 e clique em Salvar. Na lista: `Reserva #1 | Ana | Quarto 101 (simples) | 3 noite(s) | R$ 450.00`, e embaixo `Faturamento: R$ 1830.00`
8. Marque a reserva 2 e clique em Excluir. Aparece a pergunta `Excluir reserva #2?`; responda Sim. Ela sai da lista, aparece `Excluída: reserva #2` e embaixo `Faturamento: R$ 1110.00`
9. Feche e abra de novo. A lista mostra só as reservas 1 e 3 e `Faturamento: R$ 1110.00`.
