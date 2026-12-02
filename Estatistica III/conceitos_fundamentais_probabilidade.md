## Conceitos fundamentais de probabilidade

No quadro, o espaço amostral é representado por $S$. No notebook, também aparecem as notações $U$ e $\Omega$ para o mesmo conceito.

### Experimento aleatório

Um **experimento aleatório** ($E$) é a realização ou observação de um fenômeno cujo resultado não pode ser previsto com certeza antes de ocorrer.

| Experimento | Descrição |
| --- | --- |
| $E_1$ | Lançar uma moeda honesta três vezes e registrar os resultados na ordem em que saem. Usamos $C$ para cara e $K$ para coroa. |
| $E_2$ | Lançar dois dados honestos de seis faces e registrar as faces do primeiro e do segundo dado. |
| $E_3$ | Selecionar ao acaso um ponto $(x,y)$ em um disco de raio $1$ centrado na origem $(0,0)$. |
| $E_4$ | Medir a vida útil $T$, em horas, de um equipamento eletrônico. |
| $E_5$ | Retirar uma carta de um baralho completo de $52$ cartas. |

### Espaço amostral

O **espaço amostral** ($S$) é o conjunto de todos os resultados possíveis de um experimento aleatório. Quando $S$ é finito, $n(S)$ indica o número de resultados possíveis.

#### $S_1$ — Três lançamentos de uma moeda

$$
S_1 = \{CCC, CCK, CKC, KCC, CKK, KCK, KKC, KKK\}
$$

Cada lançamento tem dois resultados possíveis. Assim, $n(S_1)=2^3=8$.

#### $S_2$ — Lançamento de dois dados

$$
S_2 = \{(i,j)\mid i,j\in\{1,2,3,4,5,6\}\}
$$

Em cada par $(i,j)$, $i$ é a face do primeiro dado e $j$ é a face do segundo. Assim, $(1,2)$ e $(2,1)$ são resultados distintos. Há $6$ possibilidades para cada dado, de modo que $n(S_2)=6^2=36$.

#### $S_3$ — Ponto em um disco

$$
S_3 = \{(x,y)\in\mathbb{R}^2\mid x^2+y^2\leq 1\}
$$

No desenho do quadro, também aparece a circunferência concêntrica de raio $1/2$. Seus pontos satisfazem $x^2+y^2=1/4$. O disco limitado por essa circunferência inclui todos os pontos com $x^2+y^2\leq 1/4$.

#### $S_4$ — Vida útil de um equipamento

$$
S_4 = \{T\in\mathbb{R}\mid T\geq 0\} = [0,\infty)
$$

#### $S_5$ — Carta de um baralho

$$
\begin{aligned}
S_5 ={}& \{A_o,2_o,\ldots,K_o,\ A_c,2_c,\ldots,K_c,\\
       &\phantom{\{} A_p,2_p,\ldots,K_p,\ A_e,2_e,\ldots,K_e\}.
\end{aligned}
$$

Os índices $o$, $c$, $p$ e $e$ indicam ouros, copas, paus e espadas. Cada naipe tem $13$ cartas, com valores $A,2,3,\ldots,10,J,Q,K$. Assim, $n(S_5)=4\cdot13=52$. Há $26$ cartas vermelhas, $26$ pretas e $12$ figuras ($J$, $Q$ e $K$ de cada naipe).

### Evento

Um **evento** é qualquer subconjunto do espaço amostral associado a um experimento. Cada resultado que pertence ao evento é um resultado favorável à sua ocorrência.

#### $A_1$ — Sair pelo menos uma coroa em $E_1$

$$
A_1 = S_1\setminus\{CCC\}
    = \{CCK,CKC,KCC,CKK,KCK,KKC,KKK\}
$$

Logo, $n(A_1)=7$.

#### $A_2$ — Sair faces iguais em $E_2$

$$
A_2 = \{(1,1),(2,2),(3,3),(4,4),(5,5),(6,6)\}
$$

Esses pares ficam na diagonal da tabela de resultados dos dois dados. Logo, $n(A_2)=6$.

#### $A_3$ — O ponto sorteado em $E_3$ pertencer ao disco de raio $1/2$

$$
A_3 = \{(x,y)\in S_3\mid x^2+y^2\leq 1/4\}
$$

#### $A_4$ — A vida útil medida em $E_4$ ser inferior a 5.000 horas

$$
A_4 = \{T\in S_4\mid T<5000\} = [0,5000)
$$

#### $A_5$ — Sair um rei em $E_5$

$$
A_5 = \{K_o,K_c,K_p,K_e\}
$$

Há um rei de cada naipe. Logo, $n(A_5)=4$.

### Número de eventos em um espaço amostral finito

Se $S=\{a,b,c\}$, seus subconjuntos são

$$
\varnothing,\quad
\{a\},\quad \{b\},\quad \{c\},\quad
\{a,b\},\quad \{a,c\},\quad \{b,c\},\quad \{a,b,c\}
$$

Há $2^3=8$ eventos, incluindo o evento impossível $\varnothing$ e o evento certo $S$. Em geral, um espaço amostral com $n$ elementos tem $2^n$ eventos, pois cada resultado pode ser incluído ou excluído de um subconjunto.
