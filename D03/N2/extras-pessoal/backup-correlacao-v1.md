# Backup: resposta de correlação e causalidade, versão 1 (2026-12-04)

> Apoio pessoal, fora da entrega. Texto da célula de resposta logo abaixo do
> título "Correlação e causalidade (depois do E4, entregue com a N2)" em
> `D03/AO1/03-estatistica.ipynb`, antes da versão simplificada. Para voltar,
> copie o texto abaixo da linha e cole na célula.

---

**Uma correlação real nos dados e duas (ou mais) explicações não causais:** R:

**A correlação: vibração × falha.** Nos 60 casos, as máquinas que falharam têm vibração média de **5,0 mm/s**, contra **3,4 mm/s** nas que não falharam. A correlação é **r = 0,37**, com intervalo de 95% de **[0,11; 0,62]** por reamostragem dos casos (semente 20260901). É positiva com folga, mas a força exata é incerta com 60 casos. Na base inteira do AI4I (10.000 linhas), o mesmo proxy dá r = 0,26.

A leitura ingênua seria "vibração alta causa falha, então basta vigiar a vibração". Há pelo menos três explicações que não passam por essa causa:

1. **Confundimento (causa comum).** A vibração deste conjunto **não é medida**: é um proxy calculado a partir de RPM e torque (`FONTE-casos-lab-06-v2.md`), porque o AI4I não tem sensor de vibração. Na simulação do AI4I, as falhas por potência (PWF) e por sobrecarga (OSF) são **definidas** a partir de torque e RPM. Vibração e falha andam juntas porque as duas dependem do torque e do RPM, e não porque uma provoque a outra. Mexer na "vibração" não mudaria nada.
2. **Viés de seleção.** Os 60 casos não são uma amostra aleatória: foram escolhidos por mim, com **26,7% de falhas contra 3,4% na base**, e os casos difíceis foram escolhidos perto dos limiares do agente. Quando se escolhe casos pelo desfecho, a relação entre as variáveis muda. O valor maior aqui (0,37 contra 0,26) é compatível com isso, mas **não prova**: o 0,26 da base está dentro do intervalo [0,11; 0,62].
3. **Causalidade reversa (no domínio real).** Numa planta de verdade, a máquina que está degradando, prestes a falhar, passa a vibrar mais. É o processo de falha que produz a vibração, e não a vibração que produz a falha. Para o AMS isso não atrapalha a previsão (a vibração continua sendo um bom sinal de alerta), mas proíbe a conclusão "reduzir a vibração evita a falha".

**O que isso permite ao AMS:** usar a vibração como **sinal** para recomendar inspeção ou parada, que é o que a linha de base faz. Não permite afirmar que ela **causa** a falha, nem que o limiar de 7,0 mm/s funciona em máquinas reais, porque aqui ela é um proxy derivado.

**Alerta: uma correlação forte sem causa nenhuma.** Por família de máquina, o ROBOT falhou em **8 de 18** casos (44%) e o COMPRESSOR em **1 de 16** (6%). Parece um achado, mas `tipo_maquina` é uma **família fictícia, sorteada** (seeds 99 e 42, ver `dados/FONTE.md`): nenhuma causa é possível, é o acaso de um sorteio sobre 60 casos. E é exatamente essa variável que a regra de histórico da variante B usa ("1 ou mais falhas recentes da mesma família"). Parte dos 6 falsos alarmes da B vem de uma regra que aprendeu a confiar numa correlação espúria. Uma correlação com uma só leitura é uma correlação mal examinada; esta, examinada, não tem leitura causal nenhuma.
