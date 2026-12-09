#### Tamanho do Espaço Amostral ($n$) e o Princípio Fundamental da Contagem

Para **eventos independentes** em que as possibilidades não mudam de uma etapa para a outra.

A fórmula deduzida ($n = p^k$, onde $p$ é o número de possibilidades de uma etapa e $k$ é o número de repetições) é uma aplicação direta do **Princípio Fundamental da Contagem** (ou Princípio Multiplicativo).

## Por que funciona nesses exemplos?

Em ambos os casos, cada lançamento é independente do anterior e o número de opções permanece igual:

* **Moeda (3 lançamentos):** Cada lançamento tem **2** possibilidades (Cara ou Coroa). Como são 3 lançamentos, multiplicamos as opções de cada etapa:
  $$2 \times 2 \times 2 = 2^3 = 8$$
  *(Espaço amostral: $S_1 = \{CCC, CCK, CKC, KCC, CKK, KCK, KKC, KKK\}$)*

* **Dado (2 lançamentos):** Cada lançamento tem **6** possibilidades (1 a 6). Em 2 lançamentos, fazemos:
  $$6 \times 6 = 6^2 = 36$$

## Quando essa regra NÃO se aplica?

É importante ter atenção a dois cenários em que você não poderá usar apenas a potência ($p^k$), mas sim a multiplicação etapa por etapa:

1. **Eventos diferentes combinados:** Se você lançar uma moeda (2 opções) e depois um dado (6 opções), o número de elementos do espaço amostral será:
   $$2 \times 6 = 12$$

2. **Eventos sem reposição (dependentes):** Se você tiver um baralho de 52 cartas e tirar 2 cartas **sem devolvê-las** ao monte, a primeira retirada tem 52 opções, mas a segunda terá apenas 51. Nesse caso, o total será:
   $$52 \times 51 = 2.652 \quad (\text{e não } 52^2)$$
