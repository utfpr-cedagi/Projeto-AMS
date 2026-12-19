# Folha de projeção — o ponto de equilíbrio do meu sistema

*(material do aluno — D4-E4 slide 46; viaja também no pacote `D4-08-custo.zip`,
ao lado da tabela de preços. Tenha a TABELA-DE-PRECOS.md na mão.)*

Os cinco passos do slide 46, um campo cada. **Escreva a unidade ao lado de cada
número** — soma de unidades diferentes é o erro que este bloco existe para
matar. Onde faltar um número que você não tem, **declare a sua premissa e de
onde ela saiu**.

## Passo 1 — requisições por dia, a partir de mil usuários

Mil usuários **não** são mil requisições (slide 43): cada pessoa volta algumas
vezes, e cada pergunta pode gerar chamadas internas.

| campo | |
|---|---|
| Requisições por dia por usuário *(premissa sua — de onde saiu?)* | ______ requisições/dia por usuário |
| Chamadas internas por pergunta *(premissa sua — de onde saiu?)* | ______ chamadas |
| **Volume projetado** = 1.000 usuários × ______ × ______ | ______ **requisições/dia** |

## Passo 2 — o custo em API para esse volume

Primeiro o custo **por requisição**. A tarifa é por **milhão de tokens** (tabela
de preços, §1); a densidade por requisição é uma **premissa** (a da ficha é de
**2.000 tokens de entrada e 500 de saída**, TABELA-DE-PRECOS §4).

| campo | |
|---|---|
| Tokens de entrada por requisição *(premissa + fonte)* | ______ tokens |
| Tokens de saída por requisição *(premissa + fonte)* | ______ tokens |
| Tarifa de entrada *(tabela, US$ por milhão)* | US$ ______ /milhão |
| Tarifa de saída *(tabela, US$ por milhão)* | US$ ______ /milhão |
| **Custo por requisição** *(soma das duas parcelas, já divididas por 1 milhão)* | US$ ______ **por requisição** |
| **Custo mensal em API** = custo por requisição × volume × **30 dias** | US$ ______ **por mês** |

*Referência do material para calibrar (slide 33): mil requisições/dia na
densidade da ficha custam ≈ US$ 48/mês; 5 mil/dia, ≈ US$ 240/mês.*

## Passo 3 — o custo fixo da máquina alugada

| campo | |
|---|---|
| Tarifa da máquina *(tabela de preços §2, US$ por hora)* | US$ ______ **por hora** |
| **Custo mensal da máquina** = tarifa × **730 horas** | US$ ______ **por mês** |

*Referência do material (slide 33): a placa da ficha, 730 horas, custa
≈ US$ 248/mês — **com mil ou com 5.170 requisições/dia, o mesmo preço.***

Declare aqui a sua **taxa de utilização** (slide 47): quanto da hora paga é de
fato usada. **Uso concentrado em três horas por dia é 12% de utilização** — e a
máquina custa igual nas outras 21 horas.

| campo | |
|---|---|
| **Taxa de utilização declarada** *(premissa sua — de onde saiu?)* | ______ % |

## Passo 4 — o volume em que os dois se cruzam

A conta, por extenso, com as unidades ao lado de cada termo:

> **custo mensal da máquina** (US$ por mês) **÷ 30 dias** = custo da máquina por
> dia (US$ por dia);
>
> **custo da máquina por dia** (US$ por dia) **÷ custo por requisição em API**
> (US$ por requisição) = **volume de cruzamento** (requisições por dia).

| campo | |
|---|---|
| Custo da máquina por dia = US$ ______ ÷ 30 | US$ ______ **por dia** |
| **Volume de cruzamento** = ______ ÷ ______ | ______ **requisições/dia** |

*EXEMPLO com número redondo (não é o do caso): máquina de US$ 300/mês ÷ 30 =
US$ 10/dia; API a US$ 0,002 por requisição → cruzamento em 5.000
requisições/dia.*

## Passo 5 — comparação e conclusão em uma frase

| campo | |
|---|---|
| Volume projetado (passo 1) | ______ requisições/dia |
| Volume de cruzamento (passo 4) | ______ requisições/dia |

Muito abaixo do cruzamento → API. Muito acima → máquina. Perto → a decisão
passa por privacidade e operação, que não estão nesta folha.

**Minha conclusão, em UMA frase:**

> …
