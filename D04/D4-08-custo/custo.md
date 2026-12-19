# Ficha de custo do meu projeto (AMS — Lab 07)

> Preços: **somente** os da `TABELA-DE-PRECOS` do pacote (compilada em
> 02/09/2026), cada um com a data da linha. Nada de preço de memória. Valores em
> US$. Cache de contexto e processamento em lote **não entram na conta** (ver
> seção 7). Cada premissa é do autor e está na seção 2.

---

## 1. O que este projeto faz, e quanto ele é chamado

- **O que faz:** o AMS (Assistente de Manutenção Segura) recebe uma ordem de
  serviço (máquina + leitura de sensores + descrição da intervenção), estima o
  nível de risco de falha, indica as normas aplicáveis (NR-10/12/35) e recomenda
  bloqueio/etiquetagem (LOTO). A decisão final é do técnico. **Esta conta supõe o
  cenário em que o AMS usa um LLM**; a API hoje no ar (Lab 06) decide pela linha
  de base e não chama modelo.
- **Quem chama, e com que frequência:** **premissa do autor, sem medição**: 1.000
  usuários por dia × 3 consultas por usuário × 4 chamadas internas por consulta =
  **12.000 requisições/dia**.
- **Tamanho típico de uma chamada:** 2.000 tokens de entrada e 500 de saída —
  a densidade da ficha (`TABELA-DE-PRECOS` §4, "sistema com recuperação"). Não foi
  medida no AMS.

---

## 2. Premissas

| Premissa | Valor que adotei | De onde veio |
|---|---|---|
| Requisições por dia | 12.000 requisições/dia (1.000 × 3 × 4) | decisão do autor, sem medição |
| Tokens de entrada por requisição | 2.000 tokens | TABELA-DE-PRECOS §4 |
| Tokens de saída por requisição | 500 tokens | TABELA-DE-PRECOS §4 |
| Dias de operação por mês | 30 dias | TABELA-DE-PRECOS §4 |
| Horas de máquina por mês | 730 h | folha de projeção, passo 3 |
| Taxa de utilização | 33,3% (8 h por dia de uso, 24 h pagas) | decisão do autor, sem medição |
| Armazenamento acumulado ao fim de um ano | não estimado | sem preço na tabela para o meu caso (ver seção 7) |
| Tráfego de saída por mês | ≈ 0,72 GB | só a resposta sai; ≈ 4 caracteres por token ≈ 2 KB por resposta × 360.000 respostas/mês; premissa do autor, sem medição |

---

## 3. Os três cenários

### Cenário A — camadas gratuitas

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---|---|---|
| Modelo por API, cota gratuita | 15 a 20 requisições/dia (teto) | US$ 0 (TABELA §5, 2026) | US$ 0, **mas não sustenta a carga** |
| Banco gerenciado | — | não consta na tabela | não precificado |
| Armazenamento de objetos | — | não consta na tabela | não precificado |
| Publicação da API | — | não consta na tabela | não precificado |

**Onde este cenário para de servir:** a cota é de 3 requisições por minuto e
40 mil tokens por dia na soma da conta (TABELA §5). Uma requisição consome
2.500 tokens: 2.500 ÷ 40.000 = 6,25% da cota diária numa requisição só, teto
prático de **15 a 20 requisições/dia**. A carga de 12.000/dia é **600 a 800 vezes**
o teto (12.000 × 2.500 = 30 milhões de tokens/dia contra 40 mil); mesmo o limite
por minuto estoura (12.000 ÷ 1.440 min ≈ 8,3 requisições/min contra 3). O sistema
não fica lento: devolve erro de excesso de pedidos e para. **Resultado: inviável,
e o limite é 15 a 20 requisições/dia.**

### Cenário B — API paga

Modelo: gpt-4.1 mini (TABELA §1, abr/2026).

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---|---|---|
| Modelo por API, entrada | 720 milhões de tokens/mês (12.000 × 2.000 × 30) | US$ 0,40 por milhão (abr/2026) | US$ 288,00 |
| Modelo por API, saída | 180 milhões de tokens/mês (12.000 × 500 × 30) | US$ 1,60 por milhão (abr/2026) | US$ 288,00 |
| Banco gerenciado | — | não considerado (Postgres local do projeto; ver seção 7) | não precificado |
| Armazenamento de objetos | — | não consta na tabela | não precificado |
| Tráfego de saída | ≈ 0,72 GB/mês | US$ 0,09 por GB (§3, 2026) | ≈ US$ 0,06 |

**Total precificado: ≈ US$ 576,06/mês para 12.000 requisições/dia**
(= US$ 0,0016 por requisição × 12.000 × 30, mais o tráfego). **O custo acompanha o
uso:** dobrar a carga dobra a conta.

### Cenário C — máquina com placa, alugada

Placa: RTX 4090 (24 GB), RunPod, especializada (TABELA §2, ago/2026).

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---|---|---|
| Hora de máquina com placa | 730 h/mês (serve de 0 até o que a placa aguentar por dia) | US$ 0,34 por hora (ago/2026) | US$ 248,20 |
| Armazenamento anexo | — | não consta na tabela | não precificado |
| Tráfego de saída | ≈ 0,72 GB/mês | US$ 0,09 por GB (§3, 2026) | ≈ US$ 0,06 |

**Total precificado: ≈ US$ 248,26/mês, o mesmo com 1.000 ou com 12.000
requisições/dia** — desde que a placa aguente o ritmo (ver seção 7). **O custo
acompanha o calendário, não o uso.** Com utilização de 33,3% (8 h de uso em 24 h
pagas), a hora **realmente usada** custa US$ 0,34 ÷ 0,333 ≈ **US$ 1,02**.

---

## 4. Em unidades físicas

| Grandeza | Volume por mês |
|---|---|
| Tokens de entrada | 720 milhões |
| Tokens de saída | 180 milhões |
| Horas de máquina | 730 h pagas (≈ 243 h usadas, a 33,3%) |
| GB armazenados | não estimado (sem preço na tabela) |
| GB trafegados | ≈ 0,72 GB |

---

## 5. O ponto de equilíbrio

Em que volume o cenário C passa a custar menos que o B?

- **Ponto de equilíbrio que encontrei:** ≈ **5.171 requisições/dia**
- **Como cheguei nele:**
  - custo por requisição na API = 2.000 × 0,40 ÷ 1.000.000 + 500 × 1,60 ÷ 1.000.000 = **US$ 0,0016** por requisição;
  - custo da máquina por dia = US$ 248,20 por mês ÷ 30 = **US$ 8,2733 por dia**;
  - equilíbrio = US$ 8,2733 por dia ÷ US$ 0,0016 por requisição = **≈ 5.171 requisições/dia**.

**Referência da disciplina:** ≈ 5.170 requisições/dia (TABELA §4). A diferença
(5.171 contra 5.170) é só arredondamento: usei as mesmas tarifas e a mesma
densidade da ficha, então não há diferença de premissa a explicar.

**Comparação com a minha carga:** 12.000 requisições/dia é ≈ 2,3 vezes o
equilíbrio. Nessa carga a API custa ≈ US$ 576 e a máquina ≈ US$ 248.

**Sensibilidade à utilização:** o equilíbrio em requisições/dia não depende da
utilização (a máquina custa o mesmo sempre), mas a utilização diz **quanto da hora
paga é aproveitada** e se o pico cabe na placa. Com 33,3%, são 12.000 requisições
em 8 h = 1.500 requisições/hora (≈ 0,42 por segundo) no pico.

---

## 6. Recomendação

- **Recomendo:** alugar a RTX 4090 no RunPod (US$ 0,34/h ≈ US$ 248/mês) para a
  carga de 12.000 requisições/dia, **desde que** um modelo de 8 a 14 bilhões de
  parâmetros quantizado cumpra o critério de aceite do AMS. Se não cumprir, API
  paga (≈ US$ 576/mês).
- **Porque:** a carga projetada é ≈ 2,3 vezes o equilíbrio (≈ 5.171/dia), e o
  custo da máquina não cresce com o uso.
- **O que mudaria a minha recomendação** (gatilhos, com o limite para esta carga):
  1. **Volume real:** se o volume medido ficar abaixo de ≈ 5.171/dia por 30 dias
     seguidos, a API passa a ser a mais barata.
  2. **Tarifa da API cai:** se o custo por requisição cair mais de ≈ 57% (de
     US$ 0,0016 para menos de ≈ US$ 0,00069, que é 248,20 ÷ (12.000 × 30)), a
     máquina deixa de compensar.
  3. **Tarifa da máquina muda:** se a hora passar de ≈ US$ 0,79 (576 ÷ 730), a API
     passa a ganhar. A própria tabela traz a RTX 4090 da comunidade (Vast.ai e
     io.net) a US$ 0,80–1,20/h, **já acima desse limite**: a recomendação vale só
     no RunPod (US$ 0,34).
  4. **Qualidade do modelo que cabe na placa:** a máquina roda modelo de 8 a 14
     bilhões quantizado, e a tabela avisa que essa classe degrada em raciocínio
     encadeado e em formato estruturado. Se reprovar no critério de aceite, a
     máquina é descartada mesmo sendo mais barata.
  5. **Latência e disponibilidade:** a rota para a costa leste dos EUA soma de 149
     a 225 ms (TABELA §2), e a máquina da comunidade pode ser interrompida sem
     aviso. Se o uso exigir resposta mais rápida do que isso, ou disponibilidade
     contínua, a decisão muda.

---

## 7. O que eu não medi

- **Cache de contexto:** fora da conta. A tabela diz que reduz o custo de leitura
  da entrada em até 90% (§1); usá-lo baixaria o custo da API e **empurraria o
  equilíbrio para um volume maior**.
- **Processamento em lote (50% da tarifa):** fora da conta, pelo mesmo motivo.
- **Banco gerenciado:** não considerado. O Postgres do projeto é local e a tabela
  só traz um banco vetorial gerenciado de referência (piso de US$ 50/mês), que não
  é o que uso.
- **Publicação da API, armazenamento de objetos e armazenamento anexo:** sem
  preço na tabela, ficam "não precificados". Armazenamento acumulado ao fim de um
  ano não foi estimado.
- **Capacidade da placa no pico:** não medi se a RTX 4090 aguenta 1.500
  requisições/hora com o modelo escolhido. Esta ficha **não usa** as medições do
  Lab 05 como evidência de capacidade.
- **Custo de operação humana** (reiniciar container, atualizar dependências,
  temperatura): real e fora da tabela; a tabela avisa que é a maior parcela que
  uma ficha costuma omitir.
- **Carga e utilização:** premissas minhas, não medidas em produção.
- **Densidade de tokens:** a da ficha (2.000/500), não a do AMS. O fator de
  chamadas internas (4) já está dentro das 12.000 requisições.
- **Observabilidade e classificadores de segurança da plataforma** (§3): não usei.
- **Energia e água:** a tabela não converte, por decisão dela (§6).
- **Câmbio:** tudo em US$, sem conversão para reais.
- **Validade:** a `TABELA-DE-PRECOS` é de 02/09/2026 e a validade é curta. Se
  alguma tarifa da §1 ou da §2 mudar, o equilíbrio precisa ser **recalculado**,
  não copiado.
