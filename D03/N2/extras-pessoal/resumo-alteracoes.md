# Resumo das alterações: lab-06, AO1 e N2 da D3

> **Apoio pessoal, fora da entrega.** Esta pasta (`D03/N2/extras-pessoal/`)
> não vai para `main`. Serve para rastrear e validar cada mudança depois do
> commit, já que o diff do git (principalmente de `.ipynb`) é difícil de ler.
> Atualizado a cada commit da AO1/N2.

Branch: `feature/D03_E04`. Ponto de partida: `4c11bb3` (lab-05 enxugado).

## Visão geral

| Commit | Data | O que foi | Arquivos principais |
|---|---|---|---|
| `c50bdf3` | 2026-11-28 | Lab-06 executado | `D03/D3-06-comparar-versoes/` inteiro, `D03/CLAUDE.md` |
| `dc8f4b8` | 2026-11-28 | Conclusão do lab-06 ajustada | `lab-06-comparar-versoes/conclusao.md` |
| `5c16735` | 2026-11-28 | Vault Obsidian sincronizado | `extras-pessoal/obsidian/` (sem a nota do D3-07) |
| `01b8de6` | 2026-11-28 | AO1: intervalo e tamanho de amostra (em andamento) | `D03/AO1/03-estatistica.ipynb` |
| `10157b1` | 2026-12-04 | AO1: correlação e causalidade, notebook executado | notebook, `anotacoes-aula.md`, `D03/N2/` |
| `2ab9659` | 2026-12-04 | **AO1 concluída**: comparação pareada + 9 correções da revisão (passos 5–8) | notebook, `extras-pessoal/` (resumo e backups) |

Comandos úteis para conferir qualquer commit:

```powershell
git show --stat <commit>                 # quais arquivos mudaram
git show <commit> -- <arquivo>           # o diff de um arquivo
git diff 4c11bb3 HEAD --stat             # tudo desde o início desta sessão
```

---

## `c50bdf3`: lab-06 executado

**Arquivos novos (pacote do professor, sem alteração):** `comum/` (4 módulos),
`enunciado.pdf`, `dados/acertos-*-discordantes.csv`.

**Arquivos do pacote com alteração sua:**

| Arquivo | O que mudou |
|---|---|
| `esqueleto.py` | TAREFA 1: `tabela_de_contingencia()` conta ambos acertam / só A / só B / ambos erram. TAREFA 2: `diferenca_por_caso()` devolve B − A caso a caso |
| `teste.py` | Linha 119: a checagem `"40" in texto` (número fixo da demo) virou `"tabela (slide 8)" in texto`, igual à versão do professor |

**Arquivos novos seus:**

| Arquivo | Conteúdo |
|---|---|
| `conclusao.md` | Gerado pelo esqueleto sobre `../../AO1/acertos.csv`, com a frase de conclusão |
| `explicacao-lab06-autor.md` | Produção própria, fora do enunciado: o que cada tarefa faz, as 4 rodadas, a leitura dos resultados |
| `D03/CLAUDE.md` | Duas linhas novas na tabela de status: D3-05 e D3-06 |

**Números para validar:** tabela 21/14/5/20 · 19 discordantes · binomial
exato p = 0,0636 · diferença −15,00 pp · intervalo 95% [−28,33; −1,67] ·
desfecho "todo negativo".

**Como validar:**

```powershell
cd D03\D3-06-comparar-versoes\lab-06-comparar-versoes
uv run python esqueleto.py --demo --saida $env:TEMP\demo.md   # tabela 40/3/8/9
uv run python teste.py                                         # critério cumprido
uv run python -m pytest teste.py -v                            # 5 passed
```

---

## `dc8f4b8`: conclusão do lab-06 ajustada

Só `conclusao.md`:

- **Frase:** o nível passou a aparecer como "95% de confiança" e o "como foram
  obtidos" ficou explícito ("as duas variantes rodaram sobre os mesmos casos,
  comparadas caso a caso").
- **Removida** a seção "Análise do Claude — rascunho para discutir em aula"
  (a discussão longa continua no `explicacao-lab06-autor.md`).
- **Mantidas** as 4 perguntas do slide 7, com a pergunta 4 ganhando números:
  B 26/60 (43%) contra linha de base 35/60 (58%).

**Como validar:** `git show dc8f4b8` (diff curto e legível) e
`uv run python teste.py` na pasta do lab.

---

## `5c16735`: vault Obsidian

Gerado por `extras-pessoal/scripts/gerar_vault.py`, sem edição à mão.
17 notas criadas, 54 atualizadas. Novas: labs D3-05 e D3-06, branches
`feature-D03_E04` e `entrega-D03_E01`, 12 notas de commit.

**Fora do commit de propósito:** `labs/D3-07-fechar-a-n2.md`, que só entra
quando o D3-07 for concluído. A nota `disciplinas/D03.md` já tem um link para
ela, que aparece como "não resolvido" até lá.

---

## `01b8de6`: AO1, intervalo e tamanho de amostra (em andamento)

Só `D03/AO1/03-estatistica.ipynb`. **As células novas ainda não foram
executadas** (isso fica para o Restart & Run All no fim da Fase 1).

| Posição | Célula | O que é |
|---|---|---|
| [0] | markdown (alterada) | Linha de **Escopo**: deixou de dizer "seções finais vazias de propósito" e passou a dizer que o notebook cobre os 4 itens da AO1 e o anexo da N2 |
| [8] | código (nova) | **Kit da disciplina**: importa `intervalo`, `casos_para_diferenca`, `poder_para`, `comparar` de `../D3-06-comparar-versoes/comum`; declara `SEMENTE = 20260901` e `NIVEL = 0.95` |
| [9] | código (nova) | **Intervalo por reamostragem**: `intervalo()` sobre os acertos de cada variante; tabela com acerto, inferior, superior, largura, reamostragens, semente |
| [10] | markdown (nova) | **R: do intervalo**: valores, largura, sobreposição que não decide nada, linha de base abaixo da meta de 80% mesmo no limite superior |
| [12] | código (nova) | **Tamanho de amostra**: taxa de base 35/60; tabela para +5/+10/+15 pp nos dois desenhos, com poder dos 60 casos; repetida com a correlação observada entre A e B |
| [13] | markdown (nova) | **R: do tamanho de amostra**: +5 pp exige 1.495 por versão ou 454 pareados; poder com 60; correlação real 0,40; implicação e proposta de 200–250 casos na D7 |

**Números para validar:**

| | Valor |
|---|---|
| Intervalo linha de base | 58,3%, [45,0%; 70,0%], largura 25 pts (= lab-05) |
| Intervalo variante B | 43,3%, [31,7%; 56,7%], largura 25 pts (= lab-05) |
| +5 pp, não pareado | 1.495 casos por versão (2.990 avaliações) |
| +5 pp, pareado (correlação 0,70 do kit) | 454 casos |
| +5 pp, pareado (correlação 0,40 observada) | 901 casos |
| Poder com 60 pareados (0,70): +5 / +10 / +15 pp | 17% / 52% / 86% |
| Poder com 60 pareados (0,40): +5 / +10 / +15 pp | 11% / 30% / 59% |

**Como validar:** abra o notebook e rode Kernel → Restart & Run All. As
tabelas das células [9] e [12] devem bater com os números acima. Para ver o
texto das células sem abrir o Jupyter:

```powershell
git show 01b8de6 -- D03/AO1/03-estatistica.ipynb
```

**Pendente de confirmação:** a proposta de ampliar para 200–250 casos na D7.

---

## Sem commit ainda

| Arquivo | O que mudou | Como conferir |
|---|---|---|
| `D03/AO1/anotacoes-aula.md` | Seção nova no fim, **"Retomada para a N2 (D3, Encontro 4)"**: a orientação do professor (concluir na N2 tudo o que ficou pendente da AO1) e a **leitura da variante B**. Todas as 26 mudanças viram "inspecionar"; 8 falhas reais rebaixadas e 6 falsos alarmes; em compensação, só 1/16 alto liberado como "seguir" (A: 5/16). Registra também a decisão de não alterar os casos. O resto do arquivo não foi tocado | `git diff D03/AO1/anotacoes-aula.md` |
| `D03/AO1/03-estatistica.ipynb` | **Passo 4, seção 9 (correlação e causalidade)**, duas células novas nas posições [15] e [16]. **Código [15]:** correlação de Pearson nos 60 casos; vibração × falha com intervalo por reamostragem dos casos; a mesma correlação na base do AI4I (proxy recalculado; usa `data/raw/` se existir, senão a amostra de 200 linhas); tabela de falha por família de máquina. **R: [16]:** a página com o par 1 (vibração × falha) e as três leituras não causais (confundimento, viés de seleção, causalidade reversa), o que isso permite ao AMS, e o parágrafo de alerta do par 2 (família de máquina × falha, variável sorteada usada pela regra da B) | `git diff D03/AO1/03-estatistica.ipynb` |

**Passo 4, texto simplificado (2026-12-04):** a célula de resposta logo
abaixo do título "Correlação e causalidade" foi trocada por uma versão com
cerca de metade do tamanho. Ficaram todos os números e as três explicações;
saíram as siglas PWF/OSF, o nome do `FONTE-casos-lab-06-v2.md`, as seeds 99
e 42 e a frase final. A versão anterior está em
[`backup-correlacao-v1.md`](backup-correlacao-v1.md). O notebook também já
foi executado e salvo pelo autor, então o diff agora inclui as saídas.

**Números do passo 4 para validar** (conferidos contra a execução em
2026-12-04, todos batem): vibração × falha r = 0,37, intervalo 95%
[0,11; 0,62] (semente 20260901) · vibração média 5,01 (falhou) × 3,41 (não
falhou) · base AI4I r = 0,26, taxa de falha 3,4% × 26,7% nos casos ·
torque × RPM na base r = −0,88 · ROBOT 8/18 falhas, COMPRESSOR 1/16.

> O bloco "Sem commit ainda" acima (passo 4 e anotações de aula) entrou no
> commit `10157b1` (2026-12-04), junto com a pasta `D03/N2/`.

## Sem commit ainda: passo 5 (2026-12-04)

`D03/AO1/03-estatistica.ipynb`, duas células novas no fim, logo abaixo do
título **"Comparação pareada (depois do E4, anexo da N2)"**:

| Célula | O que é |
|---|---|
| código | `comparar()` do kit: tabela de contingência, pares discordantes, teste (binomial exato) e p; `intervalo()` sobre a diferença B − A caso a caso (semente 20260901); desfecho (todo positivo / todo negativo / inclui o zero) |
| texto (R:) | Resultado; por que o teste (p = 0,064) e o intervalo (todo negativo) parecem discordar e a leitura honesta ("evidência moderada", não "são iguais"); o poder de 59% para 15 pp; a decisão (não trocar); por que a B erra mais (8 falhas rebaixadas, 6 falsos alarmes, mas 1/16 contra 5/16 no erro grave); o limite da independência (`EstadoDaFrota`); a frase de conclusão do lab-06 |

**Números para validar** (conferidos em execução de cópia, todos batem):
tabela 21/14/5/20 · 19 discordantes (14 só A, 5 só B) · binomial exato
p = 0,064 · diferença −15,0% · intervalo 95% [−28,3%; −1,7%] · desfecho
"todo negativo" · poder com 60 pareados e correlação 0,40 para +15 pp: 59% ·
alto decidido como baixo: A 5/16, B 1/16.

## Próximos passos (Fase 1)

- [x] Passo 4: correlação e causalidade (commit `10157b1`)
- [x] Passo 5: comparação pareada (sem commit ainda)
- [x] Passo 6 (2026-12-04): notebook executado do zero pela linha de comando
  (`jupyter nbconvert --execute --inplace`), 9 células de código em ordem,
  0 erros. `acertos.csv`, `casos-60.csv`, `relatorio-60.md` e `ao1.py` com
  `git diff` vazio. `pytest` da raiz: 78 passed; `teste.py` do lab-06:
  5 passed. Para conferir: `git diff --stat -- D03/AO1/` só deve mostrar o
  notebook.
- [x] Passo 7 (2026-12-04): revisão do `ams-critico`. Nada bloqueava; 9
  correções aplicadas (texto anterior de cada célula em
  [`backup-celulas-pre-revisao.md`](backup-celulas-pre-revisao.md)):

  | # | Onde (título da seção) | O que mudou |
  |---|---|---|
  | 1 | As duas variantes e a latência | "ainda precisa do teste pareado… não sei ainda" → remete à seção Comparação pareada |
  | 2 | As duas variantes e a latência | "a média fica perto do p50" → explica que um pico isolado muda a média entre execuções (exemplo: 2,9 ms, média 2,73 µs × p50 1,40 µs numa execução anterior). Sem números da execução atual, porque a latência muda a cada rodada |
  | 3 | Comparação pareada (R:) | "No erro mais grave a B é melhor" → "nesta amostra… só 4 casos discordantes (p ≈ 0,13): indício, não conclusão" |
  | 4 | Comparação pareada (R:) e Tamanho de amostra (R:) | Poder "perto de 59%" → "entre 55% e 59%" (55% para a piora), com a ressalva de poder pós-hoc; "explica o resultado" → "é coerente com o resultado" |
  | 5 | Comparação pareada (R:) | Por que teste e intervalo discordam: intervalo por reamostragem com 60 casos tende a sair estreito, teste exato é conservador |
  | 6 | Correlação e causalidade (R:) | Tirada a ligação ROBOT → falsos alarmes (só 1 dos 6 é ROBOT); fica só que a regra da B usa a variável sorteada |
  | 7 | Correlação e causalidade (R:) | Aviso de que o r = 0,26 exige `data/raw/` (`scripts/baixar-dados.py`) |
  | 8 | Intervalo por reamostragem (código) | Tabela agora com uma linha por variante; casos, reamostragens e semente como inteiros (a semente aparecia como 20260900) |
  | 9 | Kit (código) | Imprime o caminho relativo `D03/D3-06-comparar-versoes/comum`, não o `C:\...` |

  Reexecutado: 9 células em ordem, 0 erros, dados inalterados, 78 passed.
- [ ] Passo 6: Restart & Run All, conferir `acertos.csv` inalterado, `pytest`
- [ ] Passo 7: revisão do `ams-critico`
- [ ] Passo 8: commit final da AO1 (e atualizar este resumo)

---

## Fase 2, N2: sem commit ainda (2026-12-04)

| Arquivo | O que é | Como conferir |
|---|---|---|
| `protocolo-avaliacao.md` (raiz, **novo**) | O protocolo da N2, a partir do modelo do D3-07: cabeçalho, seções 1 a 8 respondidas e a seção extra **9. Fundamentos**. As perguntas-guia (comentários HTML) ficaram; os `[responda aqui]`, a nota "Como usar" e o exemplo do outro domínio saíram; o título perdeu o "— modelo para preencher" | Abra o arquivo; `python D03/D3-07-fechar-a-n2/conferir-entrega.py .` (rodado: 5 ✅) |
| `D03/AO1/dados/casos-espera.csv` e `depara-espera.csv` (**novos**) | Conjunto de espera: 30 casos E01–E30, mesma receita dos casos B01–B30, semente 20261204, nenhum UDI em comum com os 60. Nenhum agente rodou neles | Comando de geração no `FONTE.md`; rodado duas vezes, saída idêntica byte a byte |
| `D03/AO1/dados/FONTE.md` | Seção nova **"Conjunto de espera"**: arquivos, receita, exclusão dos 60 UDIs, semente, comando e regra de uso | `git diff D03/AO1/dados/FONTE.md` |
| `D03/N2/extras-pessoal/plano-n2.md` (**novo**) | Plano da N2: decisões A a I, etapas N1 a N7, fontes de cada seção, números | Abra o arquivo |

**Decisões que entraram no protocolo:** A (espera de 30 casos), B (+10 pp,
justificativa estatística), C (meta de 80% mantida), D (LLM: temperatura 0,
3 execuções, maioria), E (seção 9), G (R$ 0,05 por ordem), H (erro grave não
piora, por contagem), I (espera não desmente).

**Números do protocolo para validar** (todos conferidos contra as saídas do
notebook e os CSVs): acerto A 35/60 (58,3%, [45,0; 70,0]) e B 26/60 (43,3%) ·
16 parar / 12 inspecionar / 32 seguir · erro grave A 5/16, B 1/16 · recall
alto A 10/16, B 2/16 · precisão alto A 10/23, B 2/7 · +10 pp: 364 / 115 / 223
casos · +5 pp: 1.495 / 454 / 901 · poder com 60 (correlação 0,40): 30% e 11% ·
acerto da A por metade 19/30 e 16/30 · comparação 21/14/5/20, p = 0,064,
−15 pp, [−28,3; −1,7] · seção 9: −9/60, 19 discordantes, cossenos 0,94, 0,45
e 0,18, *w* = 300,008.

### Correções da revisão do `ams-critico` no protocolo (2026-12-04, sem commit)

Versão anterior em [`backup-protocolo-pre-revisao.md`](backup-protocolo-pre-revisao.md).

| # | Seção | O que mudou |
|---|---|---|
| 1 | §7, condição 1 | Exige intervalo todo acima de zero **e** p < 0,05 (antes contradizia a §5) |
| 2 | §6 e §8 | "Só distingue ~15 pp" → 15 pp com só 59% de poder; 80% só perto de 20 pp (conferido: 19 pp com 60 casos) |
| 3 | §4, ampliação | Mantém a proporção, menos atípicos (9 na base, 6 em uso, sobram 3); exclui também os UDIs da espera |
| 4 | §4, rótulo | A01–A30 escolhidos à mão (amostragem manual da D2); B e espera sorteados pelo gerador |
| 5 | §8, variável espúria | As duas versões usam a família (A com ≥ 2 falhas, B com ≥ 1): limitação das duas |
| 6 | §8, vazamento | Inclui a B (desenhada olhando os 60); 19/30 × 16/30 dentro do acaso |
| 7 | §9 | "Já aconteceu" → "há um indício… não se distingue do acaso" |
| 8 | §8 | Linha nova: vibração calculada contra a mediana do próprio lote |
| 9 | §4 | Depois de aberto, o conjunto de espera entra no de avaliação e um novo é gerado |

Conferidor depois das correções: 5 ✅. Guia da entrega em
[`guia-entrega-d3.md`](guia-entrega-d3.md).

### Pendências P1, P2, P3 e P5 (2026-12-04, sem commit)

| | Arquivo | O que mudou |
|---|---|---|
| P1 | `D03/AO1/scripts/gerador_casos.py` (**novo**) | Cópia de `extras-pessoal/scripts/gerador_casos.py`, para ir na entrega. Rodado do novo lugar, reproduz o conjunto de espera byte a byte |
| P1 | `D03/AO1/dados/FONTE.md` | Comando aponta para `D03/AO1/scripts/`; aviso de que sem `data/raw/` o carregador cai na amostra de 200 linhas e o gerador muda de resultado sem avisar |
| P1 | `protocolo-avaliacao.md` §4 | Caminho do gerador na ampliação da D7 |
| P2 | `agent-spec.md` §4 e §5 | Conjunto (60 casos, ampliação para 250), valores de hoje da linha de base (58,3%, 10/16, 10/23, 5/16), nota apontando para o protocolo; §5 com p95 ≤ 15 s e R$ 0,05. Versão anterior em `backup-agent-spec-pre-n2.md` |
| P3 | `protocolo-avaliacao.md` §3 | Semente 20260901 no parâmetro `seed` do Gemini, com a ressalva de que o provedor não garante saída idêntica |
| P5 | (nenhum arquivo) | `D03/D3-05-intervalo-e-testes/solucoes/` não vai na entrega (registrado no guia) |
