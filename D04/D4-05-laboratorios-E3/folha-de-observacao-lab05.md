# Folha de observação — Laboratório 05

**As quatro perguntas do slide 28, cada uma com o número que a sustenta.**
Respondidas por escrito, fazem parte da entrega.

**1. Qual é maior: a diferença entre p50 ou entre p95?**

p50: local **7 631,5** ms × api **898,0** ms  ·  p95: local **19 454,7** ms × api **3 308,1** ms
A diferença maior está no ( ) p50  (x) p95

(definição interpolada, do `PROTOCOLO.md`; números conferidos pelo
`teste-lab05.py`, passo 4/5 de `saida-lab05.txt`)

Em valor absoluto, a diferença do p95 (16 146,6 ms) é bem maior que a do
p50 (6 733,5 ms). Em proporção é o contrário: o local é 8,5× mais lento no
p50 e 5,9× no p95. Duas coisas explicam a cauda de cada origem:

- **local:** a latência acompanha o tamanho da resposta. As mais lentas
  são as mais longas (P19: 798 caracteres, 21 s; P05: 626, 19 s). A P01
  (13,7 s para só 47 caracteres) inclui carregar o modelo na memória,
  porque o modelo tinha sido descarregado antes da medição.
- **api:** 16 das 20 chamadas ficam entre 0,66 e 1,4 s. A P01 (2,2 s) é a
  primeira conexão com o provedor. A cauda vem de P17
  (3,0 s), P19 (3,1 s) e P20 (7,4 s), que batem com as esperas de 2 s e
  2+4 s do cliente diante do 429 da camada gratuita. A primeira rodada,
  minutos antes, foi interrompida por 429 na P15. Ou seja, o p95 da API
  mede o limite de taxa tanto quanto a rede.

&nbsp;

**2. O que aconteceu com a memória da máquina durante a execução?**

Memória em uso antes: **container do modelo 42 MiB; Windows 13,4–14,1 GB
(de 15,3 GB)** · durante a rota local: **container até 2 172 MiB; Windows até
14,96 GB** · durante a rota da API: **container ocioso (~30 MiB, modelo já
descarregado); Windows 14,77–14,87 GB**

(`exploracao-lab05-memoria-local.csv`: `docker stats` + RAM do Windows a cada
~3 s; `exploracao-lab05-memoria-api.txt`: RAM do Windows a cada ~2 s)

No destino local, o modelo ocupou ~2,1 GB dentro do container, o tamanho do
arquivo baixado (1,9 GB) mais o contexto. Isso é ~37% do limite de 5,8 GB da
máquina virtual do Docker, e levou o Windows a 98% da RAM, que já estava
alta antes. Na rota da API, a memória da máquina não muda: o custo vai para
o provedor (tokens e limite de taxa), não para a RAM local.
(No destino local, o `docker stats` do container do modelo mostra o consumo
dele; a tabela do slide 12 dá o que é esperado.)

&nbsp;

**3. A qualidade das respostas foi distinguível, no seu domínio?**

(A resposta honesta, na maioria dos casos, é que vinte perguntas não decidem —
e é o que a disciplina de estatística ensinou. Compare as respostas de UMA
pergunta das duas origens, lado a lado, e diga o que se pode afirmar com
vinte medições — e o que não se pode.)

P07, a mais próxima do AMS (é uma decisão de segurança): *«ruído metálico ao
frear e luz de freio acesa: o cliente pode dirigir até a oficina amanhã?»*
(`exploracao-lab05-p07-lado-a-lado.txt`)

| origem | resposta |
|---|---|
| local, ao vivo (1) | "Não, o cliente não deve dirigir até a oficina amanhã dada a situação dos sinais de **ronco** metálico ao **freiar** [...]" |
| local, ao vivo (2) | "[...] aconselho que o cliente não tente dirigir [...] e sim levar imediatamente a sua **viatura** à oficina." |
| api (gravação do pacote) | "**Não**, pois o ruído metálico indica desgaste extremo e falha potencial nos freios, tornando perigoso dirigir até a oficina." |

**O que se pode afirmar:** as duas origens dão a mesma decisão (não
dirigir), que é a correta. O texto da API é mais limpo e justifica pela
causa. O local erra o português ("freiar", "ronco", "viatura") e, na segunda
chamada, quase se contradiz: não dirigir, mas levar o carro "imediatamente".
A mesma pergunta, feita duas vezes ao mesmo modelo, deu duas formulações
diferentes.

**O que não se pode afirmar:** que uma origem é *melhor* no domínio. Uma
pergunta é um caso, e vinte perguntas não têm rótulo de resposta certa nem
critério de correção. O protocolo da D3 exige a unidade experimental certa,
repetições por causa do não determinismo e um intervalo de confiança antes
de dizer "melhor". O que vinte medições sustentam é **latência**, não
qualidade. E as perguntas são do domínio da oficina, não ordens de serviço
do AMS.

&nbsp;

**4. Com que premissa de concorrência você mediu?**

(x) uma chamada por vez  ( ) várias: ______

Seção 4 do `PROTOCOLO.md`, herdada do `protocolo-avaliacao.md` da D3 (§2,
"sem concorrência (uma chamada por vez), na mesma máquina"), e é o que o
`medir.py` faz. Ressalvas: "nada mais rodando" não vale estritamente para o
Windows, que estava a ~90% de RAM com outros programas, e, na API, "uma por
vez" do meu lado não impede que o limite de taxa do provedor entre no
número.
(Esta é a seção 4 do seu PROTOCOLO.md. Um número de latência sem premissa de
concorrência não significa nada.)

&nbsp;

---

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

As **medições** são todas ao vivo, nesta máquina (Windows 11, 15,3 GB, Docker
Engine 29.9.3): local no container `ollama/ollama:0.33.2` publicado em
`127.0.0.1:11435` (a 11434 é de um Ollama nativo do Windows), API com a
chave do autor. A **gravação** do pacote (`gravado-lab05/`) foi usada só
para o texto da API na pergunta 3, porque a chave não passa pelo
assistente.

&nbsp;
