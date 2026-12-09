# Probabilidade

*Transcrição das páginas 18 a 23 fotografadas. A numeração das seções foi mantida. As fórmulas estão em LaTeX.*

## Exemplo de eventos mutuamente exclusivos

Considere o experimento $E$ de jogar um dado e observar o resultado. O espaço amostral é $S=\{1,2,3,4,5,6\}$.

- $A$ corresponde à ocorrência de um número par, com $A=\{2,4,6\}$.
- $B$ corresponde à ocorrência de um número ímpar, com $B=\{1,3,5\}$.

Logo, $A\cap B=\varnothing$. Os eventos são mutuamente exclusivos, pois um mesmo lançamento só pode produzir um dos dois tipos de resultado.

## 1.6. Definição de probabilidade

Dado um experimento aleatório $E$ e seu espaço amostral $S$, a probabilidade é uma função que associa a cada evento $A$ de $S$ um número real $P(A)$ e satisfaz os seguintes axiomas.

1. $0\le P(A)\le 1$.
2. $P(S)=1$.
3. Se $A$ e $B$ são mutuamente exclusivos, isto é, $A\cap B=\varnothing$, então $P(A\cup B)=P(A)+P(B)$.

> **Anotação manuscrita junto ao título.** Na definição clássica, $P(A)=n_A/n$, em que $n_A$ é o número de resultados favoráveis a $A$ e $n$ é o número total de resultados. A fórmula vale quando os resultados são equiprováveis, como na seção 1.9.

## 1.7. Principais teoremas

### 1. Probabilidade do conjunto vazio

Se $\varnothing$ é o conjunto vazio, então $P(\varnothing)=0$.

**Demonstração.** Seja $A$ um evento qualquer. $A$ e $\varnothing$ são disjuntos, pois $A\cap\varnothing=\varnothing$. Pelo axioma III,

$$
P(A\cup\varnothing)=P(A)+P(\varnothing).
$$

Como $A\cup\varnothing=A$, segue que $P(A)=P(A)+P(\varnothing)$. Portanto, $P(\varnothing)=0$.

### 2. Probabilidade do evento complementar

Se $\overline{A}$ é o complemento de $A$, então $P(\overline{A})=1-P(A)$.

**Demonstração.** Temos $S=A\cup\overline{A}$ e $A\cap\overline{A}=\varnothing$. Pelo axioma III,

$$
P(A\cup\overline{A})=P(A)+P(\overline{A}).
$$

Como $P(S)=1$ pelo axioma II, segue que $1=P(A)+P(\overline{A})$. Logo, $P(\overline{A})=1-P(A)$.

> **Diagrama da página 19.** O retângulo representa $S$. O círculo dentro dele representa $A$. A região interna ao retângulo e externa ao círculo representa $\overline{A}$.

### 3. Probabilidade de eventos contidos em outros

Se $A\subseteq B$, então $P(A)\le P(B)$.

**Demonstração.** Pode-se escrever $B=A\cup(\overline{A}\cap B)$. Os eventos $A$ e $\overline{A}\cap B$ são mutuamente exclusivos. Assim,

$$
P(B)=P(A)+P(\overline{A}\cap B).
$$

Portanto, $P(B)-P(A)=P(\overline{A}\cap B)\ge 0$ pelo axioma I. Logo, $P(A)\le P(B)$.

> **Diagrama da página 19.** Dentro do retângulo $S$ há um círculo $B$ que contém integralmente um círculo menor $A$.

### 4. Teorema da soma

Se $A$ e $B$ são dois eventos quaisquer, então

$$
P(A\cup B)=P(A)+P(B)-P(A\cap B).
$$

**Demonstração.** Se $A$ e $B$ são mutuamente exclusivos, $P(A\cap B)=0$ e a fórmula decorre do axioma III.

No caso em que $A\cap B\ne\varnothing$, os eventos $A$ e $\overline{A}\cap B$ são mutuamente exclusivos. Pelo axioma III,

$$
P(A\cup B)=P(A)+P(\overline{A}\cap B).
$$

Por sua vez, $B$ é a união disjunta de $A\cap B$ e $\overline{A}\cap B$. Assim,

$$
P(B)=P(A\cap B)+P(\overline{A}\cap B).
$$

Substituindo $P(\overline{A}\cap B)=P(B)-P(A\cap B)$ na expressão anterior, obtém-se a fórmula do teorema.

**Exercício.** Prove o teorema da soma para três eventos.

$$
\begin{aligned}
P(A\cup B\cup C)={}&P(A)+P(B)+P(C)\\
&-P(A\cap B)-P(A\cap C)-P(B\cap C)\\
&+P(A\cap B\cap C).
\end{aligned}
$$

A sugestão é escrever $A\cup B\cup C=(A\cup B)\cup C$ e aplicar o teorema da soma.

Os axiomas e teoremas estabelecem propriedades de $P(A)$. O cálculo de seu valor depende de hipóteses adicionais sobre o experimento. Quando é preciso recorrer à experimentação, a frequência relativa $f_A$ pode servir como aproximação de $P(A)$. São grandezas distintas e a aproximação pode ser grosseira.

## 1.8. Probabilidades finitas dos espaços amostrais finitos

Seja $S=\{a_1,a_2,\ldots,a_n\}$ um espaço amostral finito. O evento simples $\{a_i\}$ recebe a probabilidade $p_i$, com as condições

$$
p_i\ge 0 \quad (i=1,2,\ldots,n)
\qquad\text{e}\qquad
p_1+p_2+\cdots+p_n=1.
$$

A probabilidade $P(A)$ de um evento composto é a soma das probabilidades dos pontos amostrais que pertencem a $A$.

### Exemplo da corrida de cavalos

Três cavalos, $A$, $B$ e $C$, disputam uma corrida. A probabilidade de $A$ vencer é o dobro da de $B$, e a de $B$ é o dobro da de $C$. Qual é a probabilidade de vitória de cada um?

Fazendo $P(C)=p$, temos $P(B)=2p$ e $P(A)=4p$. Como a soma das probabilidades é 1,

$$
p+2p+4p=1 \quad\Rightarrow\quad p=\frac17.
$$

Logo, $P(A)=4/7$, $P(B)=2/7$ e $P(C)=1/7$.

Qual é a probabilidade de $B$ ou $C$ vencer? Como os eventos são mutuamente exclusivos,

$$
P(B\cup C)=P(B)+P(C)=\frac27+\frac17=\frac37.
$$

> **Correção de símbolo.** Na linha intermediária do exemplo impresso aparece $A\cup B$. A pergunta e o cálculo numérico correspondem a $B\cup C$.

## 1.9. Espaços amostrais finitos equiprováveis

Quando se atribui a mesma probabilidade a cada ponto amostral, o espaço é chamado **equiprovável** ou **uniforme**. Se $S$ contém $n$ pontos, cada ponto tem probabilidade $1/n$. Se o evento $A$ contém $r$ pontos, então

$$
P(A)=r\cdot\frac1n=\frac rn
=\frac{\text{número de casos favoráveis (N.C.F.)}}
{\text{número total de casos (N.T.C.)}}.
$$

### Exemplo I. Sorteio de uma carta

Escolha aleatoriamente uma carta de um baralho com 52 cartas. Considere $A=\{\text{a carta é de ouros}\}$ e $B=\{\text{a carta é uma figura}\}$.

$$
P(A)=\frac{\text{número de cartas de ouros}}{\text{número de cartas}}
=\frac{13}{52}=\frac14.
$$

$$
P(B)=\frac{\text{número de figuras}}{\text{número de cartas}}
=\frac{12}{52}=\frac3{13}.
$$

O cálculo da probabilidade em espaços equiprováveis reduz-se a um problema de contagem. A análise combinatória ajuda a determinar os números de casos favoráveis e de casos possíveis. A combinação de $r$ elementos tomados $p$ a $p$, com $p\le r$, é dada por

$$
C_{r,p}=\binom{r}{p}=\frac{r!}{p!(r-p)!}.
$$

Aqui, $r!=r(r-1)(r-2)\cdots1$ e $p!=p(p-1)(p-2)\cdots1$, com $0!=1$.

**Exemplo.** Quantas comissões de três pessoas podem ser formadas em um grupo de dez pessoas?

$$
C_{10,3}=\binom{10}{3}
=\frac{10!}{3!(10-3)!}
=\frac{10\cdot9\cdot8\cdot7!}{3\cdot2\cdot7!}=120.
$$

### Exemplo II. Peças defeituosas

Num lote de 12 peças, 4 são defeituosas. Duas peças são retiradas aleatoriamente. Calcule as probabilidades de que

a. ambas sejam defeituosas;
b. ambas sejam não defeituosas;
c. ao menos uma seja defeituosa.

**Solução.** O número total de pares possíveis é

$$
\binom{12}{2}=\frac{12!}{2!(12-2)!}
=\frac{12\cdot11\cdot10!}{2\cdot10!}=66.
$$

**a. Ambas defeituosas.** Para $A=\{\text{ambas são defeituosas}\}$, há $\binom42=6$ pares favoráveis. Logo,

$$
P(A)=\frac6{66}=\frac1{11}.
$$

**b. Ambas não defeituosas.** Para $B=\{\text{ambas são não defeituosas}\}$, há $\binom82=28$ pares favoráveis. Logo,

$$
P(B)=\frac{28}{66}=\frac{14}{33}.
$$

**c. Ao menos uma defeituosa.** O evento $C=\{\text{ao menos uma é defeituosa}\}$ é o complemento de $B$. Logo,

$$
P(C)=1-P(B)=1-\frac{14}{33}=\frac{19}{33}.
$$

## Exercícios — Série I — Capítulo 1

### 1. Lançamento de um dado e uma moeda

Lance um dado e uma moeda.

**a)** Construa o espaço amostral.

**b)** Enumere os seguintes eventos.

- $A=\{\text{coroa e número par}\}$.
- $B=\{\text{cara e número ímpar}\}$.
- $C=\{\text{número múltiplo de 3}\}$.

**c)** Expresse os eventos.

1. $\overline{B}$.
2. $A$ ou $B$ ocorrem.
3. $B$ e $C$ ocorrem.
4. $\overline{A\cup B}$.
