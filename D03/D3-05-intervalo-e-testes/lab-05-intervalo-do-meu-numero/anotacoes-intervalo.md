# Anotações — Laboratório 05, o intervalo do meu número

Origem: ..\..\AO1\acertos.csv · semente 20260901 · nível 0.95 — o passo 5
do slide 20, registrado sem ninguém copiar nada à mão.

| variante | casos | taxa | intervalo 95% | largura |
|---|---:|---:|---|---:|
| linha_de_base | 60 | 0.5833 | [0.4500; 0.7000] | 0.2500 |
| linha_de_base (metade) | 30 | 0.5667 | [0.4000; 0.7333] | 0.3333 |
| variante_b | 60 | 0.4333 | [0.3167; 0.5667] | 0.2500 |
| variante_b (metade) | 30 | 0.4333 | [0.2667; 0.6000] | 0.3333 |

A largura com metade dos casos cresceu, para cada variante; a razão média foi ×1.33, perto de raiz de dois (1.4142) — e não perto do dobro: é o erro padrão encolhendo com a raiz de n (slide 15). A razão de CADA variante oscila em volta do valor previsto, porque percentil de reamostragem em dados de 0 e 1 anda em degraus.

## As quatro perguntas do slide 21

**1. Qual a largura do intervalo da sua métrica principal?**

R: A métrica principal é o acerto geral da ação (60 casos). Nas duas variantes o intervalo de 95% tem largura de 0,25, ou 25 pontos percentuais. A linha de base acerta 58,3%, com intervalo [45,0%; 70,0%]. A variante B acerta 43,3%, com intervalo [31,7%; 56,7%].

**2. Os intervalos das duas variantes se sobrepõem?**

R: Sim, entre 45,0% e 56,7%, uma faixa de 11,7 pontos. Pela tabela, B parece pior: o ponto central dela fica 15 pontos abaixo, e a borda de cima de B mal passa da borda de baixo da linha de base. Mas a sobreposição sozinha não decide nada (slide 17). Quem decide é o intervalo da diferença pareada, que fica pro lab-06.

**3. Com metade dos casos, quanto a largura cresceu?**

R: Com 30 casos (as linhas alternadas), a largura passou de 0,25 para 0,333 nas duas variantes, um fator de ×1,33. Isso fica perto de √2 (1,41) e longe do dobro: pra cortar a largura pela metade, eu precisaria de 4× mais casos (240), não de 2×.

**4. O que essa largura permite afirmar ao seu cliente?**

R: "Nos 60 casos de teste, o assistente na versão atual escolhe a ação certa em cerca de 58% das ordens de serviço. Com 95% de confiança, o valor real fica entre 45% e 70%. É um apoio que erra com frequência, e a decisão de parar ou bloquear continua sendo do técnico. Ainda não dá pra afirmar que a mudança testada (B, que exige duas evidências antes de mandar parar) é pior com segurança, isso depende da comparação pareada."
