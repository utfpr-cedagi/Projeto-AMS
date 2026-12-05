# D03 — Disciplina 3 do curso CEDAGI

Uma pasta por laboratório, numerada `D3-0N-slug`; cada pacote extrai na
raiz do repositório (não é um projeto separado) — mesmo padrão de `D02`.

## Laboratórios

| Pasta | Laboratório | Status |
|---|---|---|
| `D3-01-vetores-do-meu-dominio` | Vetores do meu domínio | entregue |
| `D3-02-descida-de-gradiente` | Descida de gradiente, à mão | entregue (`entrega/D03_E01`) |
| `D3-03-estatistica-descritiva` | Estatística descritiva | entregue (`entrega/D03_E01`); o `medidas.py` é usado pelo notebook da AO1 |
| `D3-04-mapa-do-espaco` | Mapa do espaço (vetores) | entregue (`entrega/D03_E01`) |
| `D3-05-intervalo-e-testes` | Intervalo do meu número | executado (`anotacoes-intervalo.md`) |
| `D3-06-comparar-versoes` | Meu agente melhorou? (teste pareado) | executado sobre `AO1/acertos.csv` (`conclusao.md`); `teste.py` ajustado igual ao do professor; `explicacao-lab06-autor.md` é produção própria; o `comum/` é dependência do notebook da AO1 |
| `D3-07-fechar-a-n2` | Fechar a N2 (modelo do protocolo e conferidor) | concluído: `protocolo-avaliacao.md` na raiz, `conferir-entrega.py .` com 5 ✅ (rodar com a raiz como argumento) |
| `AO1/` + `N2/` | Atividade Orientada 1 e entrega final (N2) | AO1 concluída no `03-estatistica.ipynb` (anexo da N2); conjunto de espera e gerador em `AO1/dados/` e `AO1/scripts/`; `N2/extras-pessoal/` é apoio pessoal (plano, guia da entrega, resumo) e nunca vai para `main` |

Cada lab tem o critério de aceite e os passos completos no seu
`enunciado.pdf` — leia-o antes de supor o formato de uma entrega.

## Curso vs. produção própria

Decisão do autor: em D03, os laboratórios ficam na estrutura **exatamente
como o pacote do curso entrega** — tudo dentro da pasta `D3-0N-slug/`,
sem subpasta separando o que é do curso do que é autoral (entrega final,
notas, dados próprios ficam soltos ao lado de `enunciado.pdf`/`esqueleto.py`/
`teste.py`, ex.: `pares-surpreendentes.md` e `saida-esqueleto.txt` em
`D3-01`, `anotacoes.md` em `D3-02`).

Isso é diferente do que `D02/D2-06-agente-baseline/` faz (lá existe uma
subpasta `adaptacao-ams/` com tudo que o autor produziu — ver
[`D02/CLAUDE.md`](../D02/CLAUDE.md)). Essa separação por subpasta **não foi
estendida pra D03** — foi tentada e revertida de propósito nos dois labs em
andamento (`D3-01`, `D3-02`): o autor preferiu manter a estrutura que o
professor passou. `adaptacao-ams/` continua sendo uma particularidade só de
`D2-06`, não um padrão do projeto.

O diário de execução entre laboratórios que ficava solto em
`D03/protocolo.md` foi absorvido pelos notebooks de protocolo estatístico
em [`extras-pessoal/notebooks/`](../extras-pessoal/notebooks/) — hoje não
há mais nada solto na raiz de `D03/` fora dos `D3-0N-slug/`.

## `dados/` de cada lab

Quando um lab tem pasta `dados/` (`D3-01`, `D3-04`), o `dados/FONTE.md`
local já documenta a procedência — nos dois casos vistos até agora, os
vetores `manutencao-*`/`generico-*` vieram pré-calculados do pacote da
disciplina (não foram gerados pelo autor), então `dados/` inteira é do
curso, igual ao resto do lab.

`D03/AO1/dados/` é o primeiro caso diferente: a AO1 não tem pacote de
curso (só o `enunciado.pdf` do professor), então todo o conteúdo de
`dados/` ali é produção própria — os 60 casos de avaliação (30 de D02
adaptados ao esquema novo de `tipo_maquina`/`qualidade_produto` + os 30
novos de D03) e o de-para combinado, gerados por
`extras-pessoal/scripts/adaptar_casos_lab06.py`. Ver
`D03/AO1/dados/FONTE.md` para a proveniência completa e por que o
arquivo original de D02 (`casos-lab-06-v2.csv`) não foi tocado.
