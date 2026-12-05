# Backup: células antes das correções da revisão do ams-critico (2026-12-04)

> Apoio pessoal, fora da entrega. Texto de cada célula de `D03/AO1/03-estatistica.ipynb` antes do passo 7. Índice = posição contando do 0.

---

## Célula 4 (markdown)

````
## As duas variantes e a latência

**Pareamento (acertos de cada variante, em quantos casos discordam e a favor de quem):** R:
- A acerta **35/60 (58%)** e a B acerta **26/60 (43%)**.
- Discordam em **19 casos: 14 a favor da A e 5 a favor da B**.
- Todas as 26 decisões que a B muda viram "inspecionar".
- A B ganha em 5 casos, em que a A parava com um sinal isolado.
- A B perde em 14: 8 falhas reais rebaixadas para inspecionar e 6 falsos alarmes causados pelo histórico.
- Pelas métricas da §4 (tabela acima), a B piora o recall da classe "alto" (10/16 → 2/16), mas reduz os casos de risco alto liberados como "seguir" (5/16 → 1/16). Nenhuma das duas atinge as metas.
- A diferença de 15 pp ainda precisa do teste pareado (D3-06, N2). Por enquanto: **não sei ainda**.
- Ressalva: a A foi calibrada nos casos A01–A30 e a B foi pensada olhando estes 60 casos, então as duas podem estar otimistas.
- A A acerta 19/30 nos casos da D2, contra 21/30 na D2, porque a família de máquina foi sorteada de novo (erros novos em A15 e A21).
- Ressalva sobre o histórico: `tipo_maquina` é uma família fictícia sorteada (seeds 99 e 42, ver `dados/FONTE.md`). Os 6 falsos alarmes da B e as regras de família da A dependem desse sorteio, então parte da diferença entre A e B é ruído do próprio sorteio, não evidência de que histórico por família ajuda ou atrapalha no domínio.

**Latência (p50 e p95, e por que a média engana em tempo de resposta):** R:
- São 3.000 decisões por variante. p50 e p95 ficam na casa de 1 µs a poucos µs; os valores exatos estão na tabela e mudam a cada execução.
- A B é cerca de 2× mais lenta que a A no p50 e no p95 (confere mais condições por caso). As duas ficam na casa dos µs, várias ordens de grandeza abaixo do limite de cerca de 15 s da §5, então a diferença não pesa na escolha. Com relógio de resolução ~0,1 µs, os valores saem quantizados.
- Tempo de resposta tem cauda longa: poucas chamadas lentas puxam a média para cima. O p50 mostra o caso típico, e o p95 o pior caso frequente (1 em 20).
- Neste agente de regras a média fica perto do p50. A diferença pesa de verdade no agente com LLM (D10).
````

---

## Célula 8 (code)

````
# Kit da disciplina: comum/ do pacote D3-06 (os módulos são idênticos aos do D3-05)
import sys
from pathlib import Path

KIT = Path("../D3-06-comparar-versoes/comum").resolve()
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))

from reamostragem import intervalo
from amostra import casos_para_diferenca, poder_para
from comparar import comparar

SEMENTE = 20260901   # a mesma dos laboratórios 05 e 06: sem semente, o número não é reproduzível
NIVEL = 0.95
print(f"kit: {KIT} · semente {SEMENTE} · nível {NIVEL}")
````

---

## Célula 9 (code)

````
# Intervalo de confiança por reamostragem da métrica primária (acerto geral), por variante
intervalos = {nome: intervalo(acertos[nome].to_numpy(), nivel=NIVEL, semente=SEMENTE)
              for nome in ["linha_de_base", "variante_b"]}

pd.DataFrame({nome: {"casos": len(acertos),
                     "acerto geral": i.estimativa,
                     "inferior": i.inferior,
                     "superior": i.superior,
                     "largura": i.largura,
                     "reamostragens": i.repeticoes,
                     "semente": i.semente}
              for nome, i in intervalos.items()}).round(4)
````

---

## Célula 13 (markdown)

````
**Quantos casos para detectar +5 pontos, nos dois desenhos, e a implicação para o projeto:** R:
- Taxa de base declarada na chamada: **58,3%** (35/60, a linha de base). Poder 80%, significância 5% bilateral, `casos_para_diferenca()` do kit (`comum/amostra.py`).
- **+5 pp (o que o enunciado pede):** **1.495 casos por versão** no desenho não pareado (2.990 avaliações) contra **454 casos** no pareado, com a correlação padrão do kit (0,70). O pareamento economiza 85% das avaliações.
- **O que os 60 casos de hoje compram (poder, desenho pareado):** 17% para +5 pp, 52% para +10 pp e **86% para +15 pp**. Só uma diferença da ordem de 15 pontos tem boa chance de aparecer.
- **A correlação real é menor que a do kit.** Entre os acertos de A e B ela é **0,40**, porque a B muda muito o comportamento (26 das 60 decisões). Com 0,40, os +5 pp pedem **901 casos pareados**, os +15 pp pedem 98, e o poder com 60 casos cai para 59% em +15 pp. A conta com 0,70 é otimista para variantes tão diferentes quanto as nossas.
- **Implicação:** com o conjunto atual, só dá para procurar honestamente diferenças de 15 pontos ou mais. A diferença observada entre A e B (−15 pp) está exatamente nessa borda, o que explica o resultado no limite da seção "Comparação pareada". Melhorias de 5 pontos exigem centenas de casos, fora do alcance da rotulagem manual.
- **O que faria valer a pena ampliar:** uma próxima variante que prometa ganho da ordem de 10 pontos. Isso pede entre 115 e 223 casos pareados (com correlação de 0,70 a 0,40). Ampliar para cerca de **200–250 casos** na D7 é o tamanho que torna essa pergunta respondível.
````

---

## Célula 15 (code)

````
# Correlação e causalidade: o que anda junto nos 60 casos, e o mesmo na base inteira do AI4I
casos_df = pd.read_csv(ARQUIVO_DE_CASOS)
numericas = ["temperatura_c", "vibracao_mm_s", "horas_desde_manutencao", "falhou_depois"]
print("correlação de Pearson nos 60 casos:")
display(casos_df[numericas].corr().round(2))

# O par escolhido: vibração × falha, com o intervalo por reamostragem (sorteando CASOS, não valores soltos)
vib = casos_df["vibracao_mm_s"].to_numpy()
falha = casos_df["falhou_depois"].to_numpy()
CORRELACAO_VIBRACAO = intervalo(
    np.arange(len(casos_df)),
    estatistica=lambda idx: np.corrcoef(vib[idx.astype(int)], falha[idx.astype(int)])[0, 1],
    nivel=NIVEL, semente=SEMENTE)
print(f"vibração × falha: r = {CORRELACAO_VIBRACAO.estimativa:.2f}, "
      f"intervalo 95% [{CORRELACAO_VIBRACAO.inferior:.2f}; {CORRELACAO_VIBRACAO.superior:.2f}]")
print(casos_df.groupby("falhou_depois")[["vibracao_mm_s"]].mean().round(2)
      .rename(index={0: "não falhou", 1: "falhou"}).T.to_string())

# A mesma correlação na base do AI4I: o proxy de vibração recalculado com a fórmula do
# FONTE-casos-lab-06-v2.md (mediana da base, não das 30 linhas). data/raw/ não é versionado:
# sem ele, cai na amostra de 200 linhas (rode scripts/baixar-dados.py para a base inteira).
BASE = Path("../../data/raw/ai4i2020.csv")
if not BASE.exists():
    BASE = Path("../../data/amostra/ai4i2020.csv")
base = pd.read_csv(BASE)
rpm, torque = base["Rotational speed [rpm]"], base["Torque [Nm]"]
base["vibracao_proxy"] = 2.0 + 10.0 * (0.5 * (rpm - rpm.median()).abs() / rpm.median()
                                       + 0.5 * (torque - torque.median()).abs() / torque.median())
print(f"\nbase: {BASE.as_posix()} ({len(base)} linhas) · taxa de falha {base['Machine failure'].mean():.1%} "
      f"(nos 60 casos: {casos_df['falhou_depois'].mean():.1%})")
print(f"vibração × falha na base: r = {base['vibracao_proxy'].corr(base['Machine failure']):.2f}")
print(f"torque × RPM na base: r = {torque.corr(rpm):.2f} (o proxy soma os dois)")

# O alerta: uma correlação forte numa variável SORTEADA
print("\nfalha por família de máquina (tipo_maquina é fictícia, sorteada com seeds 99 e 42):")
display(pd.crosstab(casos_df["tipo_maquina"], casos_df["falhou_depois"], margins=True,
                    rownames=["família"], colnames=["falhou"]))
````

---

## Célula 16 (markdown)

````
**Uma correlação real nos dados e duas (ou mais) explicações não causais:** R:

**A correlação: vibração × falha.** Nos 60 casos, as máquinas que falharam vibram em média **5,0 mm/s**, e as que não falharam, **3,4 mm/s**. A correlação é **r = 0,37**, com intervalo de 95% de **[0,11; 0,62]** (reamostragem dos casos, semente 20260901). Na base inteira do AI4I (10.000 linhas) ela é **0,26**. A relação é real, mas isso não quer dizer que a vibração cause a falha. Há três outras explicações:

1. **Causa comum (confundimento).** O AI4I não tem sensor de vibração. Neste conjunto, ela é **calculada a partir de RPM e torque**, e no AI4I as falhas também são definidas a partir de RPM e torque. As duas andam juntas porque vêm da mesma origem.
2. **Viés de seleção.** Os 60 casos foram escolhidos por mim, com **26,7% de falhas, contra 3,4% na base**. Escolher casos pelo resultado muda a relação entre as variáveis. O r maior aqui é compatível com isso, mas não prova nada, porque o 0,26 da base cabe dentro do intervalo.
3. **Causalidade reversa.** Numa planta real, a máquina que está quebrando passa a vibrar mais. É a falha a caminho que produz a vibração, e não o contrário.

**O que o AMS pode fazer com isso:** usar a vibração como **sinal de alerta** para inspecionar ou parar, que é o que a linha de base já faz. Ele **não** pode afirmar que a vibração causa a falha, nem que o limiar de 7,0 mm/s vale para máquinas reais.

**Alerta: uma correlação sem causa nenhuma.** O ROBOT falhou em **8 de 18** casos e o COMPRESSOR em **1 de 16**. Parece um achado, mas a família de máquina foi **sorteada** (ver `dados/FONTE.md`). A diferença é puro acaso. E é justamente essa variável que a regra de histórico da variante B usa, o que ajuda a explicar parte dos 6 falsos alarmes da B.
````

---

## Célula 19 (markdown)

````
**A comparação executada, o que ela permite decidir e a frase de conclusão:** R:

**O resultado.** Dos 60 casos, as duas variantes acertam juntas em 21 e erram juntas em 20. Esses 41 casos não dizem nada sobre qual é melhor. A diferença está nos **19 pares discordantes**: em **14** só a linha de base acertou, e em **5** só a B. Com menos de 25 discordantes, o teste certo é o **binomial exato**, que dá **p = 0,064**. A B acertou **15 pontos percentuais a menos** (43,3% contra 58,3%), com intervalo de 95% da diferença de **[−28,3; −1,7] pp**.

**Os dois números parecem discordar.** O intervalo fica todo abaixo de zero, mas o teste não rejeita no limiar de 0,05. Os dois métodos não são o mesmo cálculo, e o resultado está exatamente na fronteira: o limite superior fica a um caso do zero, e o p fica logo acima de 0,05. A leitura honesta é que a evidência de piora é **moderada**, e não que "não há diferença". O teste não rejeitar não prova que as versões são iguais. Isso já era esperado pelo tamanho de amostra: com 60 casos pareados e a correlação observada entre A e B (0,40), o poder para detectar 15 pp fica perto de 59%.

**O que isso permite decidir:** **não trocar** para a B. Em nenhuma leitura ela é melhor na métrica primária. O que não dá para afirmar com folga é que ela é pior.

**Por que a B erra mais.** A piora não vem de liberar máquinas perigosas. Todas as decisões que a B muda em relação à A viram "inspecionar". Ela rebaixa **8 falhas reais** de "parar" para "inspecionar", porque passa a exigir duas evidências, e gera **6 falsos alarmes**, porque o histórico conta com uma falha só. Em compensação, a B libera como "seguir operando" só **1 de 16** máquinas de risco alto, contra **5 de 16** na A. A taxa de acerto trata todo erro como igual. No erro mais grave do AMS, a B é melhor. Isso vai para o protocolo da N2, na escolha da métrica (item 2) e nos riscos (item 8).

**Limite desta comparação.** O teste e a reamostragem tratam os 60 casos como independentes, mas não são totalmente: o agente guarda o histórico de falhas de um caso para o outro (`EstadoDaFrota`). Isso pode deixar o intervalo um pouco mais estreito do que deveria.

**A frase de conclusão:** a variante B (confirmação por duas evidências antes de parar) acertou **15 pontos percentuais a menos** que a linha de base, com intervalo de 95% da diferença de **[−28,3; −1,7] pp**, sobre **60 casos rotulados** da AO1 em que as duas variantes rodaram sobre os mesmos casos, comparadas caso a caso (19 discordantes, 14 contra a B e 5 a favor; binomial exato, p = 0,064). Isso basta para **não trocar de versão**, mas não basta para afirmar com folga que ela é pior.
````
