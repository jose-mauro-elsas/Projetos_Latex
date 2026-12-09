# Axiomas e teoremas de probabilidade

## 1. Notação

| Símbolo | Significado |
| --- | --- |
| $S$ | Espaço amostral, que reúne todos os resultados possíveis. |
| $\varnothing$ | Conjunto vazio, que representa o evento impossível. |
| $A^c$ | Complementar de $A$, formado pelos resultados de $S$ que estão fora de $A$. |
| $A\cup B$ | União. Ocorre pelo menos um dos eventos $A$ e $B$. |
| $A\cap B$ | Interseção. Ocorrem ambos os eventos $A$ e $B$. |
| $A\subseteq B$ | Todo resultado de $A$ também pertence a $B$. |

## 2. Axiomas

### Axioma 1 — Limites da probabilidade

Para qualquer evento $A$,

$$
0\leq P(A)\leq 1
\qquad\text{e}\qquad
0\leq P(A^c)\leq 1.
$$

### Axioma 2 — Probabilidade do espaço amostral

$$
P(S)=1.
$$

### Axioma 3 — Aditividade para eventos mutuamente exclusivos

Se $A_1\cap A_2=\varnothing$, os eventos são mutuamente exclusivos e vale

$$
P(A_1\cup A_2)=P(A_1)+P(A_2).
$$

A soma direta também vale para uma coleção finita de eventos mutuamente exclusivos dois a dois.

## 3. Teoremas

### Teorema 1 — Probabilidade do evento impossível

$$
P(\varnothing)=0.
$$

### Teorema 2 — Probabilidade do evento complementar

$$
P(A^c)=1-P(A)
\qquad\text{ou, equivalentemente,}\qquad
P(A)=1-P(A^c).
$$

Se for mais fácil calcular a probabilidade de que $A$ não ocorra, use o complementar.

### Teorema 3 — Monotonicidade

$$
A\subseteq B \quad\Longrightarrow\quad P(A)\leq P(B).
$$

### Teorema 4 — Teorema da soma (inclusão-exclusão)

**Dois eventos**

$$
P(A\cup B)=P(A)+P(B)-P(A\cap B).
$$

Subtraímos a interseção porque seus resultados entraram nas duas probabilidades somadas.

**Três eventos**

$$
\begin{aligned}
P(A_1\cup A_2\cup A_3)
={}& P(A_1)+P(A_2)+P(A_3)\\
&-P(A_1\cap A_2)-P(A_1\cap A_3)-P(A_2\cap A_3)\\
&+P(A_1\cap A_2\cap A_3).
\end{aligned}
$$

**Quatro eventos**

$$
\begin{aligned}
P(A_1\cup A_2\cup A_3\cup A_4)
={}& P(A_1)+P(A_2)+P(A_3)+P(A_4)\\
&-P(A_1\cap A_2)-P(A_1\cap A_3)-P(A_1\cap A_4)\\
&-P(A_2\cap A_3)-P(A_2\cap A_4)-P(A_3\cap A_4)\\
&+P(A_1\cap A_2\cap A_3)+P(A_1\cap A_2\cap A_4)\\
&+P(A_1\cap A_3\cap A_4)+P(A_2\cap A_3\cap A_4)\\
&-P(A_1\cap A_2\cap A_3\cap A_4).
\end{aligned}
$$

## 4. Consulta rápida para os exercícios

| Se o enunciado pede... | Use... |
| --- | --- |
| “$A$ não ocorre” | $P(A^c)=1-P(A)$. |
| “$A$ ou $B$”, incluindo a possibilidade de ambos | $P(A\cup B)$, pelo teorema da soma. |
| “$A$ ou $B$”, com eventos mutuamente exclusivos | $P(A)+P(B)$. |
| “Pelo menos um evento ocorre” | A união dos eventos ou $1$ menos a probabilidade de nenhum ocorrer. |
| “Nenhum dos eventos ocorre” | O complementar da união. Para dois eventos, $P((A\cup B)^c)=1-P(A\cup B)$. |
| “Apenas um de dois eventos ocorre” | $P(A\cup B)-P(A\cap B)$. |
| Comparar $P(A)$ e $P(B)$ quando $A\subseteq B$ | $P(A)\leq P(B)$. |
