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

R: 0,25 (25 pontos) nas duas: linha de base [45,0%; 70,0%], variante B [31,7%; 56,7%].

**2. Os intervalos das duas variantes se sobrepõem?**

R: Sim, entre 45,0% e 56,7%. Isso sozinho não decide nada; a comparação pela diferença fica pro lab-06.

**3. Com metade dos casos, quanto a largura cresceu?**

R: ×1,33 nas duas (0,25 → 0,333), perto de √2 (1,41), não do dobro.

**4. O que essa largura permite afirmar ao seu cliente?**

R: A versão atual acerta entre 45% e 70% das ordens de serviço. Ainda não dá pra afirmar que a variante B é pior.
