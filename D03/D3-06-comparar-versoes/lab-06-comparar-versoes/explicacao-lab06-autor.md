# Lab 06 — meu agente melhorou? (explicação do autor)

> **Produção própria, fora do enunciado.** Os entregáveis do lab são o
> `esqueleto.py` com as duas TAREFAS preenchidas e o
> [`conclusao.md`](conclusao.md), onde fica a frase oficial. Este arquivo
> só explica o que foi feito e por quê.

## A pergunta

A variante B da AO1 é melhor que a linha de base? Para responder, as duas
foram rodadas sobre os **mesmos 60 casos** rotulados
([`../../AO1/acertos.csv`](../../AO1/acertos.csv)). Cada linha é um caso,
com 0 (errou) ou 1 (acertou) para cada variante.

- **Linha de base (A):** para a máquina com uma única evidência de sensor
  (a primeira condição que casa decide).
- **Variante B:** só manda parar quando duas evidências independentes
  confirmam (vibração, desgaste, histórico de falhas). Com uma só, manda
  inspecionar. Detalhes em [`../../AO1/ao1.py`](../../AO1/ao1.py).

## Por que comparação pareada

Os casos são os mesmos para as duas variantes, então o certo é comparar
**caso a caso**, e não calcular uma taxa para cada variante e ver se os
intervalos se sobrepõem. No lab-05 os dois intervalos se sobrepunham
(45–70% e 32–57%), e isso não decidia nada (slide 17 do E3). O que
importa é a **diferença** em cada caso.

## O que eu escrevi (as duas TAREFAS)

**TAREFA 1, a tabela de contingência:** percorre os pares (a, b) e conta
as quatro situações.

| | B acertou | B errou |
|---|---|---|
| **A acertou** | ambos acertam | só A |
| **A errou** | só B | ambos erram |

Só as duas casas de discordância (só A, só B) informam qual versão é
melhor. Quando as duas acertam ou as duas erram, o caso não diz nada
sobre a diferença.

**TAREFA 2, o vetor da diferença:** `B − A` caso a caso. Dá +1 quando só a
B acerta, −1 quando só a A acerta e 0 quando concordam. A média desse
vetor é a diferença de taxa, e é sobre ele que a reamostragem calcula o
intervalo.

```python
def diferenca_por_caso(vetor_a, vetor_b):
    return np.asarray(vetor_b, dtype=int) - np.asarray(vetor_a, dtype=int)
```

O teste estatístico e a reamostragem são do kit (`comum/comparar.py` e
`comum/reamostragem.py`). Não mexi neles.

## As quatro rodadas

Semente 20260901 e nível de 95% em todas.

| Conjunto | Tabela (AA/sóA/sóB/EE) | Discordantes | Teste | p | Diferença | Intervalo 95% | Desfecho |
|---|---|---:|---|---:|---:|---|---|
| `--demo` (slide 8) | 40/3/8/9 | 11 | exato | 0,227 | +8,3 pp | [−1,7; +20,0] | inclui o zero |
| `--poucos` | 40/0/5/15 | 5 | exato | 0,063 | +8,3 pp | [+1,7; +16,7] | todo positivo |
| `--muitos` | 20/12/18/10 | 30 | aproximado | 0,273 | +10,0 pp | [−8,3; +28,3] | inclui o zero |
| **meus dados (AO1)** | **21/14/5/20** | **19** | **exato** | **0,064** | **−15,0 pp** | **[−28,3; −1,7]** | **todo negativo** |

Os pares `--poucos` e `--muitos` servem só para ver a escolha do teste
mudar. Abaixo de 25 discordantes o kit usa o **binomial exato**, porque a
aproximação qui-quadrado erra a taxa de falso alarme com tão poucos
casos. A partir de 25 passa para o **qui-quadrado aproximado**.

## O que os meus números dizem

- A B acertou **9 casos a menos** que a linha de base (−15 pontos
  percentuais).
- Dos 19 casos em que as duas discordaram, a linha de base ganhou 14 e a
  B ganhou 5.
- O teste foi o **exato** (19 < 25), com p = 0,064.

### Os dois métodos discordam na borda

| Método | Resultado | Leitura |
|---|---|---|
| Intervalo por reamostragem | [−28,3; −1,7], todo negativo | "consistente com piora" |
| Binomial exato | p = 0,064 > 0,05 | "não se distingue do acaso" |

Não é erro de conta. O resultado está em cima da linha:

- o limite superior −1,7 pontos é **1 caso em 60**. Basta um caso mudar
  de lado para o intervalo encostar no zero;
- com amostra pequena e dados de 0 e 1, o intervalo percentil por
  reamostragem tende a sair um pouco estreito (otimista), enquanto o
  binomial exato é conservador. Na borda é esperado que um rejeite e o
  outro não;
- o `--poucos` mostra o mesmo conflito com o sinal invertido (p = 0,063 e
  intervalo todo positivo).

### A decisão não depende de qual método ganha

Nas duas leituras a ação é a mesma: **não trocar de versão**. O conflito
só muda o adjetivo, entre "descartar a B" e "a B não mostrou ganho". Por
isso a frase do `conclusao.md` fica com a versão mais cautelosa: os dados
bastam para não trocar, mas não para afirmar com folga que a B é pior.

### O que a taxa de acerto não mostra

A taxa trata todo erro como igual. No AMS não é assim: errar mandando
**seguir operando** quando devia parar é pior do que parar sem
necessidade. A B foi feita justamente para parar menos. Se os 14 casos
em que ela erra forem desse tipo, a piora é mais grave do que os 15
pontos sugerem. O próximo passo seria abrir esses 14 casos e ver para
qual ação a B errou. Isso não faz parte deste lab.

## Ajuste no `teste.py` (validado com o professor)

A versão original do `teste.py` não passava sobre os meus dados. A
checagem da tabela procurava literalmente o texto `"40"`, que é um número
da tabela da **demo**. Com a minha tabela (21/14/5/20), ela nunca passava,
mesmo com o `conclusao.md` gerado pelo próprio esqueleto. Não inseri um
"40" artificial para forçar a aprovação.

Levei a questão ao professor. Ele já tinha feito o mesmo ajuste na versão
dele, e apliquei a alteração idêntica:

```diff
-    if "40" not in texto or "pares discordantes" not in texto:
+    if "tabela (slide 8)" not in texto or "pares discordantes" not in texto:
```

Agora a checagem confere o rótulo da linha que o esqueleto escreve, e não
um número fixo, então aceita qualquer tabela. Os 4 testes das TAREFAS
continuam exigindo 40/3/8/9 sobre a demo, que é o que valida a contagem.

## Como reproduzir

Da pasta `lab-06-comparar-versoes/`:

```powershell
..\..\..\.venv\Scripts\python.exe esqueleto.py ..\..\AO1\acertos.csv
..\..\..\.venv\Scripts\python.exe teste.py
```

Se o `conclusao.md` já existir, a rodada nova grava em `conclusao-nova.md`
e preserva a frase escrita.
