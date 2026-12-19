# Recomendação de arquitetura — AMS (Lab 07)

*(resposta do autor sobre o `recomendacao-modelo.md`, que fica como veio no pacote)*

---

**1. A recomendação, em uma frase**

> Alugar a RTX 4090 no RunPod (US$ 0,34/h ≈ US$ 248/mês) para 12.000 requisições/dia,
> ≈ 2,3 vezes o equilíbrio de ≈ 5.171/dia — desde que um modelo de 8 a 14 bilhões
> quantizado passe no critério de aceite do AMS; se não passar, API paga.

**2. As premissas, numeradas, com o valor de cada uma**

| nº | Premissa | Valor | De onde veio |
|---|---|---|---|
| 1 | Requisições por dia (a partir de mil usuários) | 12.000 requisições/dia (1.000 × 3 × 4) | decisão do autor, sem medição |
| 2 | Tokens por requisição (entrada e saída) | 2.000 e 500 tokens | TABELA-DE-PRECOS §4 |
| 3 | **Taxa de utilização** | 33,3% (8 h de uso por dia) | decisão do autor, sem medição |
| 4 | Dias por mês e horas de máquina | 30 dias; 730 h | TABELA §4 e folha de projeção |
| 5 | Tráfego de saída | ≈ 0,72 GB/mês (≈ 2 KB × 360.000 respostas) | premissa do autor, sem medição |
| 6 | Modelo de API comparado | gpt-4.1 mini | linha em negrito da TABELA §1 |
| 7 | Placa comparada | RTX 4090, RunPod, especializada | linha em negrito da TABELA §2 |

**3. A conta, com volume ao lado de cada preço**

| Opção | Volume que sustenta | Custo mensal | Fonte e data da tarifa |
|---|---|---|---|
| Camada gratuita da API | 15 a 20 requisições/dia | US$ 0 — **não sustenta a carga** (12.000/dia é 600 a 800× o teto) | TABELA §5 (2026) |
| API paga, gpt-4.1 mini | 12.000 requisições/dia | ≈ US$ 576 (US$ 0,0016 por requisição) | US$ 0,40 e US$ 1,60 por milhão, abr/2026 (§1) |
| API paga, gpt-4.1 mini | 5.171 requisições/dia | ≈ US$ 248 (**equilíbrio**) | idem |
| Placa alugada, 730 h | 12.000 requisições/dia (e qualquer volume que a placa aguente) | ≈ US$ 248 | US$ 0,34 por hora, ago/2026 (§2) |

Tráfego de saída (≈ 0,72 GB/mês a US$ 0,09/GB, §3, 2026) ≈ US$ 0,06 nas duas
opções pagas. Com utilização de 33,3%, a hora **usada** da máquina custa ≈ US$ 1,02.

**4. O que faria esta recomendação mudar**

> Refazer a conta se o volume medido ficar abaixo de ≈ 5.171/dia por 30 dias
> seguidos; se o custo por requisição na API cair mais de ≈ 57% (abaixo de
> ≈ US$ 0,00069); se a hora da máquina passar de ≈ US$ 0,79 (a RTX 4090 da
> comunidade, a US$ 0,80–1,20/h, já passa); se o modelo que cabe na placa
> reprovar no critério de aceite do AMS; ou se a latência (a rota para a costa
> leste soma 149–225 ms) ou a disponibilidade exigidas não forem atendidas.

**5. O que não foi considerado, e por quê**

> Cache de contexto e processamento em lote, por decisão de escopo (reduziriam o
> custo da API e empurrariam o equilíbrio para cima). Banco gerenciado, publicação
> da API e armazenamento, por não terem preço na tabela para o meu caso. Custo de
> operação humana da máquina. Capacidade da placa no pico (1.500 requisições/hora),
> que não foi medida. Carga e utilização são premissas, não medições. Energia e
> água, fora do escopo da tabela. A conta supõe o AMS usando LLM; a API em produção
> hoje decide pela linha de base.

---

Fonte e data de cada tarifa: `TABELA-DE-PRECOS`, compilada em 02/09/2026
(pesquisa P03). Validade curta: se uma tarifa da §1 ou da §2 mudar, recalcular o
equilíbrio.

- [x] nenhum custo por token somado com custo por hora sem o volume declarado
- [x] a calculadora do fornecedor não foi usada como conta final
- [x] tráfego de saída e armazenamento considerados (armazenamento declarado fora, com o porquê)
- [x] nenhuma conclusão de "mais barato" sem a faixa em que vale
