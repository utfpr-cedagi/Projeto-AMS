# Conclusão — meu agente melhorou? (Laboratório 06)

Conjunto: ../../AO1/acertos.csv · 60 casos pareados · semente 20260901

Os números que a frase precisa (slide 10 do D3-E4), já medidos:

- tabela (slide 8): ambos acertam 21; só linha_de_base 14; só variante_b 5; ambos erram 20
- pares discordantes: 19 (5 favoráveis a variante_b, 14 favoráveis a linha_de_base)
- teste pareado: binomial_exato (p = 0.0636) — escolhido porque 19 < 25 discordantes
- diferença observada: variante_b -15.00 pontos percentuais sobre linha_de_base
- intervalo da diferença, 95%: [-28.33; -1.67] pontos
- desfecho (slide 9): INTERVALO TODO NEGATIVO — a diferença é consistente com piora: descartar a variante.

## A frase de conclusão defensável (slide 10)

As quatro peças: (1) a diferença observada, com a unidade; (2) o
intervalo, com o nível; (3) sobre quantos casos, e como obtidos;
(4) o que isso permite ou não permite decidir. O formato está no
slide 11. Escreva a SUA frase, com os números acima:

R: A variante B (confirmação por duas evidências antes de parar) acertou
15 pontos percentuais a menos que a linha de base (−9 casos), com
intervalo de 95% da diferença de [−28,3; −1,7] pontos, sobre os mesmos 60
casos rotulados da AO1 avaliados de forma pareada (19 discordantes, 14
contra a B e 5 a favor; binomial exato, p = 0,064). Isso basta para não
trocar de versão, porque em nenhuma leitura a B é melhor, mas não basta
para afirmar com folga que ela é pior: o limite superior fica a um caso
do zero e o teste exato não rejeita no limiar de 0,05.

## Análise do Claude — rascunho para discutir em aula

> Não é a resposta final. A última pergunta o professor vai responder com
> a turma; isto aqui é só a linha de raciocínio, para comparar depois.

**As quatro perguntas do slide 7, com números:**

1. **Quantos discordantes?** 19 dos 60 casos (14 só a linha de base
   acerta, 5 só a B acerta). Os 41 concordantes (21 + 20) não dizem nada
   sobre qual é melhor e saem do teste.
2. **Exato ou aproximado?** Exato (binomial), porque 19 < 25. Com tão
   poucos discordantes, o qui-quadrado erraria a taxa de falso alarme.
3. **O intervalo inclui o zero?** Não: [−28,3; −1,7] pontos, todo
   negativo. Pela regra do slide 9, o desfecho é "consistente com piora".
4. **Recomendação a quem paga a conta:** manter a linha de base e não
   investir em pôr a B em produção do jeito que está.

**O ponto que merece a discussão: os dois métodos discordam na borda.**

- O **intervalo por reamostragem** diz "piora" (todo negativo).
- O **teste exato** diz "não se distingue do acaso" (p = 0,064 > 0,05).

Não é erro de conta. As duas ferramentas respondem quase a mesma
pergunta, mas por caminhos diferentes, e aqui o resultado está bem em
cima da linha:

- o limite superior −1,7 pontos equivale a **1 caso** em 60 (1/60). Basta
  um caso mudar de lado para o intervalo encostar no zero;
- o intervalo percentil por reamostragem, com n pequeno e dados 0/1,
  costuma sair um pouco **estreito demais** (otimista), enquanto o
  binomial exato é **conservador**. Na borda, é esperado que um rejeite e
  o outro não;
- o par `--poucos` do pacote mostra o mesmo fenômeno ao contrário: p =
  0,0625 com intervalo todo positivo [+1,7; +16,7].

**Por que a decisão não depende de quem "ganha":** as duas leituras levam
à mesma ação, **não trocar**. O conflito só muda o adjetivo: "descartar
a B" (intervalo) contra "a B não mostrou ganho; ampliar o conjunto se
ainda houver interesse" (teste). A frase acima fica com a versão mais
cautelosa, que se sustenta em qualquer das duas leituras.

**O que os números não respondem (e importa no AMS):** a taxa de acerto
trata todo erro como igual. Num sistema de segurança, não é: a B foi
feita para evitar paradas desnecessárias, e se os 14 casos em que ela
erra forem do tipo "seguir operando quando deveria parar" (falso
negativo de risco), a piora é mais grave do que os 15 pontos sugerem. O
próximo passo seria abrir esses 14 casos e ver para qual ação a B errou.
