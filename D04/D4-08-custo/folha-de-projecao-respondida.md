# Folha de projeção — o ponto de equilíbrio do meu sistema (respondida)

*(Lab 07 — resposta do autor sobre o modelo `folha-de-projecao.md`, que fica como
veio no pacote. Preços: só `TABELA-DE-PRECOS`, compilada em 02/09/2026.)*

## Passo 1 — requisições por dia, a partir de mil usuários

| campo | |
|---|---|
| Requisições por dia por usuário *(premissa minha — decisão do autor, sem medição)* | 3 requisições/dia por usuário |
| Chamadas internas por pergunta *(premissa minha — decisão do autor, sem medição)* | 4 chamadas |
| **Volume projetado** = 1.000 usuários × 3 × 4 | **12.000 requisições/dia** |

## Passo 2 — o custo em API para esse volume

Modelo: gpt-4.1 mini (TABELA §1, abr/2026).

| campo | |
|---|---|
| Tokens de entrada por requisição *(TABELA §4)* | 2.000 tokens |
| Tokens de saída por requisição *(TABELA §4)* | 500 tokens |
| Tarifa de entrada *(TABELA §1, abr/2026)* | US$ 0,40 /milhão |
| Tarifa de saída *(TABELA §1, abr/2026)* | US$ 1,60 /milhão |
| **Custo por requisição** = 2.000 × 0,40 ÷ 1.000.000 + 500 × 1,60 ÷ 1.000.000 = 0,0008 + 0,0008 | US$ 0,0016 **por requisição** |
| **Custo mensal em API** = 0,0016 × 12.000 × 30 dias | US$ 576,00 **por mês** |

Conferência com a referência do material: 1.000/dia → 0,0016 × 1.000 × 30 = US$ 48 ✔.

## Passo 3 — o custo fixo da máquina alugada

RTX 4090 (24 GB), RunPod, especializada (TABELA §2, ago/2026).

| campo | |
|---|---|
| Tarifa da máquina | US$ 0,34 **por hora** |
| **Custo mensal da máquina** = 0,34 × 730 horas | US$ 248,20 **por mês** |

| campo | |
|---|---|
| **Taxa de utilização declarada** *(premissa minha — decisão do autor: 8 h de uso por dia em 24 h pagas, sem medição)* | 33,3 % |

Hora realmente usada: US$ 0,34 ÷ 0,333 ≈ US$ 1,02 por hora usada. A máquina
custa o mesmo nas outras 16 horas.

## Passo 4 — o volume em que os dois se cruzam

| campo | |
|---|---|
| Custo da máquina por dia = US$ 248,20 ÷ 30 | US$ 8,2733 **por dia** |
| **Volume de cruzamento** = 8,2733 ÷ 0,0016 | **≈ 5.171 requisições/dia** |

(Referência da disciplina: ≈ 5.170; a diferença é arredondamento.)

## Passo 5 — comparação e conclusão em uma frase

| campo | |
|---|---|
| Volume projetado (passo 1) | 12.000 requisições/dia |
| Volume de cruzamento (passo 4) | ≈ 5.171 requisições/dia |

12.000 é ≈ 2,3 vezes o cruzamento: acima dele, a máquina.

**Minha conclusão, em UMA frase:**

> Com 12.000 requisições/dia, ≈ 2,3 vezes o cruzamento de ≈ 5.171/dia, a máquina
> alugada (≈ US$ 248/mês) custa menos que a API paga (≈ US$ 576/mês) — desde que o
> modelo que cabe na placa passe no critério de aceite do AMS.
