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

## Próximos passos (Fase 1)

- [ ] Passo 4: correlação e causalidade (mostrar números → você escolhe o par → página)
- [ ] Passo 5: comparação pareada (tabela, teste, intervalo da diferença, frase)
- [ ] Passo 6: Restart & Run All, conferir `acertos.csv` inalterado, `pytest`
- [ ] Passo 7: revisão do `ams-critico`
- [ ] Passo 8: commit final da AO1 (e atualizar este resumo)
