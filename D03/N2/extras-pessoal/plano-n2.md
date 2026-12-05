# Plano da N2 da D3 e do fechamento da disciplina

> **Apoio pessoal, fora da entrega.** Esta pasta (`D03/N2/extras-pessoal/`)
> não vai para `main`. O nome deste arquivo evita "protocolo-avaliacao" e
> "concl" de propósito, porque o `conferir-entrega.py` procura arquivos por
> esses pedaços de nome.

- **Enunciado:** [`../D3-N2-enunciado.pdf`](../D3-N2-enunciado.pdf)
- **Modelo do protocolo:** `D03/D3-07-fechar-a-n2/protocolo-avaliacao-modelo.md`
- **Conferidor:** `D03/D3-07-fechar-a-n2/conferir-entrega.py`
- **Prazo:** véspera da segunda sexta da D4, às 23h59 (data exata no Moodle).
- **Branch:** `feature/D03_E04`. A D4 só abre depois da etapa N7.

## Estado de partida (2026-12-04)

- **Fase 1, a AO1, está concluída** (commits `01b8de6`, `10157b1`, `2ab9659`).
  O `D03/AO1/03-estatistica.ipynb` tem o intervalo, o tamanho de amostra, a
  correlação e a comparação pareada, executado e revisado. Esse notebook é
  o anexo da N2.
- Os labs D3-01 a D3-06 estão concluídos. A tabela do `D03/CLAUDE.md` é que
  está desatualizada para D3-02, D3-03 e D3-04.

## Decisões tomadas (2026-12-04)

| | Decisão | Por quê |
|---|---|---|
| **A** | **Conjunto de espera:** 30 casos (era 20; mudado em 2026-12-04 para usar a mesma receita do gerador), linhas do AI4I que não estão nos 60 casos, sorteadas com semente declarada e guardadas sem rodar nenhum agente. Só são abertas no fim, para confirmar a variante escolhida | O modelo pergunta "QUAL arquivo é o conjunto de espera". Os 60 casos já foram vistos ao desenhar a B, então não servem de espera |
| **B** | **Melhoria mínima de interesse: +10 pp.** Exige 115 casos pareados (correlação 0,70 do kit) ou 223 (correlação 0,40 observada). Confirma a ampliação para **250 casos na D7**. Os +5 pp continuam reportados (454 ou 901 casos), mas declarados fora do alcance do projeto | Fecha a conta do tamanho de amostra com o plano da D7 |
| **C** | **Limiar de sucesso: 80%, mantido.** Declarar que nenhuma variante atinge hoje: A com 58%, B com 43%, e o limite superior do intervalo da A é 70% | Abaixar a meta depois de ver o resultado seria ajustar o critério olhando os dados |
| **D** | **Execuções por caso:** hoje 1, porque o agente é determinístico (sem temperatura nem semente). Para a futura versão com LLM: **temperatura 0, 3 execuções por caso, combinadas por maioria**; se as três decisões forem diferentes, conta como erro do caso | A saída é uma decisão (parar/inspecionar/seguir), não um número. 3 é ímpar e evita empate de dois contra dois. Contar como erro é a leitura conservadora |
| **E** | **Fundamentos: seção "9. Fundamentos: de onde vem cada número"** no fim do protocolo. Liga o acerto à média de um vetor de 0 e 1 e a comparação ao vetor diferença B − A; os embeddings ao cosseno do D3-01 e do D3-04; o treino à descida de gradiente do D3-02 (a perda é diferenciável, o acerto não, e por isso o treino usa entropia cruzada, o exercício do D3-05); e o vazamento ao sobreajuste | Vale 15% da rubrica e nenhum dos 8 itens cobre. O conferidor busca as seções por palavra-chave, então uma 9ª seção não atrapalha |
| **F** | **Escopo do fechamento:** inclui atualizar a tabela do `D03/CLAUDE.md`, só o status dos labs, sem rever o conteúdo do D3-02 e do D3-04 | A tabela está desatualizada |

## Etapas

- [x] **N1. Plano:** este arquivo.
- [x] **N2. Protocolo:** copiar o modelo para a raiz como `protocolo-avaliacao.md`
  e preencher **uma seção por vez, com revisão do autor em cada uma**. As
  perguntas e os títulos ficam, os `[responda aqui]` e os comentários-guia
  saem, e o exemplo do outro domínio é apagado no fim.
  - [x] Cabeçalho (projeto e autor)
  - [x] 1. Métrica primária
  - [x] 2. Métricas secundárias
  - [x] 3. Unidade experimental e não determinismo
  - [x] 4. Conjunto de avaliação (inclui criar o conjunto de espera, decisão A)
  - [x] 5. Procedimento de comparação
  - [x] 6. Tamanho de amostra necessário
  - [x] 7. Critério de decisão
  - [x] 8. Riscos de medição conhecidos
- [x] **N3. Fundamentos:** seção 9 (decisão E).
- [ ] **N4. Conferência:** rodar o `conferir-entrega.py` e uma revisão do `ams-critico`.
- [ ] **N5. Fechamento:** tabela do `D03/CLAUDE.md` (D3-02 a D3-07), nota do D3-07
  no vault, commit, atualização do `resumo-alteracoes.md` e push da `feature/D03_E04`.
- [ ] **N6. Entrega:** `/entrega D03_E04`. Leva o protocolo, a AO1 e as dependências
  do notebook (`D03/D3-06-comparar-versoes/comum/` e
  `D03/D3-03-estatistica-descritiva/medidas.py`). Fica fora
  `D03/N2/extras-pessoal/`. Depois vem o PR, revisado pelo autor antes de abrir.
- [ ] **N7. Encerrar a D3:** merge da `feature/D03_E04` no `uv-setup`. Só então
  nasce a `feature/D04_E01`.

## De onde vem cada seção do protocolo

| Seção | Conteúdo | Fonte |
|---|---|---|
| 1. Métrica primária | Acerto geral = decisões corretas ÷ casos, sobre os 60 casos de `casos-60.csv`; sucesso ≥ 80% (decisão C) | `agent-spec.md` §4 |
| 2. Métricas secundárias | **Custo:** zero hoje (agente de regras, sem chamadas); unidade para a versão com LLM: R$ por ordem de serviço. **Latência:** p50/p95, com premissa declarada (limite aceitável de ~15 s). **Qualidade do domínio:** risco alto liberado como "seguir", meta ≤ 5% | `agent-spec.md` §4 e §5; notebook (latência) |
| 3. Unidade experimental | O caso é uma ordem de serviço. Execuções conforme a decisão D. Limite declarado: o `EstadoDaFrota` carrega o histórico de um caso para o outro | Notebook, seção Comparação pareada |
| 4. Conjunto de avaliação | 60 casos (30 da D2 + 30 novos), rotulagem, ampliação para 250 na D7, conjunto de espera (decisão A), regra contra vazamento (não alterar casos olhando o resultado) | `D03/AO1/dados/FONTE.md`; anotações de aula |
| 5. Procedimento | Teste pareado, binomial exato com menos de 25 discordantes, significância de 5% bilateral, diferença em pp, intervalo da diferença (10.000 reamostragens, semente 20260901, 95%) | Notebook; lab-06 |
| 6. Tamanho de amostra | +10 pp de melhoria mínima (decisão B), os dois desenhos, a implicação | Notebook, seção Tamanho de amostra |
| 7. Critério de decisão | Regra de troca e a frase com as 4 peças (diferença, intervalo, casos, decisão) | Notebook; `conclusao.md` do lab-06 |
| 8. Riscos | Variante tímida, vazamento, comparações múltiplas, pseudorreplicação, latência por média, rotulador único, dependência entre casos, métrica primária × métrica de segurança apontando para lados opostos | Notebook; anotações de aula |
| 9. Fundamentos | Decisão E | Labs D3-01, D3-02, D3-04, D3-05 |

## Números que o protocolo vai citar (todos já conferidos no notebook)

- **Acerto geral:** A 35/60 (58,3%, intervalo [45,0; 70,0]); B 26/60 (43,3%, [31,7; 56,7]).
- **Comparação:** tabela 21/14/5/20, 19 discordantes, binomial exato p = 0,064,
  diferença −15 pp, intervalo [−28,3; −1,7].
- **Tamanho de amostra:**
  - +5 pp: 1.495 por versão (não pareado), 454 pareados (correlação 0,70), 901 (correlação 0,40);
  - +10 pp: 115 pareados (0,70), 223 (0,40).
- **Poder com 60 pareados (correlação 0,40):** 11% / 30% / 59% para +5 / +10 / +15 pp
  (55% para a piora de 15 pp observada).
- **Erro grave (alto liberado como "seguir"):** A 5/16, B 1/16 (4 discordantes, p ≈ 0,13).

## Decisões tomadas durante a escrita (2026-12-04)

| | Decisão |
|---|---|
| **G** | Limite de custo: **R$ 0,05 por ordem de serviço** (o `agent-spec.md` §5 dizia só "poucos centavos") |
| **H** | Critério, condição 2: a versão nova não pode liberar como "seguir" **mais** casos de risco alto que a atual (contagem, porque 16 casos não dão poder a um teste) |
| **I** | Critério, condição 4: no conjunto de espera, a versão nova não pode acertar menos que a atual; se acertar, a troca fica suspensa |
| — | Justificativa dos +10 pp: estatística (menor diferença que 250 casos decidem), não de domínio |
| — | Conjunto de espera gerado: `D03/AO1/dados/casos-espera.csv` e `depara-espera.csv`, 30 casos E01–E30, semente 20261204, nenhum UDI em comum com os 60, geração reprodutível |
