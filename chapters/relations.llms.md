# Relations

Code

Relations between sets, and three ways to draw them

Published

Last modified: 2026-12-08 13:12:56 (PST)

> **NOTE:**
>
> The topics of the Relations pages, and their order, follow the course calendar and Kameron Decker Harris’s Fall 2026 lecture notes on relations. These on this page come from those notes:
>
> - a relation from a set $A$ to a set $B$ as a subset of $A \times B$, and a relation on a set $A$ as a subset of $A \times A$;
> - the notation $a \mathrel{R} b$ for $(a, b) \in R$;
> - arrow diagrams, directed graphs and zero-one matrices as ways to draw a relation.
>
> The exercises and the examples are new.

# 1 Binary relations

> **NOTE:**
>
> **Exercise 1 (Letters in words)** Let $W = {\mathopen{}\left\{\text{cat}, \text{dog}, \text{owl}\right\}\mathclose{}}$ be a set of words and $L = {\mathopen{}\left\{\text{c}, \text{d}, \text{o}, \text{t}\right\}\mathclose{}}$ a set of letters. List the ordered pairs $(w, x)$ in the Cartesian product $W \times L$ ([Definition: Cartesian product](https://morrison-lab.github.io/mcs/chapters/sets.html#def-cartesian-product)) for which the letter $x$ appears in the word $w$.

> **NOTE:**
>
> *Solution 1*. Go through the words one at a time:
>
> - cat has the letters c and t from $L$;
> - dog has the letters d and o;
> - owl has only o, since w and l are not in $L$.
>
> So the pairs are
>
> $$(\text{cat}, \text{c}),
> \quad (\text{cat}, \text{t}),
> \quad (\text{dog}, \text{d}),
> \quad (\text{dog}, \text{o}),
> \quad (\text{owl}, \text{o}).$$
>
> The other pairs of $W \times L$, such as $(\text{owl}, \text{t})$, are left out.

> **NOTE:**
>
> **Definition 1 (Relation from one set to another)** Let $A$ and $B$ be sets ([Definition: Set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set)). A **relation from** $A$ to $B$ ([Wikipedia contributors 2026a](#ref-wikipedia_binary_relation)) is a subset ([Definition: Subset](https://morrison-lab.github.io/mcs/chapters/sets.html#def-subset)) $R$ of the Cartesian product $A \times B$ ([Definition: Cartesian product](https://morrison-lab.github.io/mcs/chapters/sets.html#def-cartesian-product)). When $(a, b) \in R$, we write $a \mathrel{R} b$ and say that $a$ is related to $b$.

> **NOTE:**
>
> **Example 1 (Words and their letters)** The pairs found in [Solution 1](#sol-word-letters) form a relation ([Definition 1](#def-binary-relation)) from $W$ to $L$,
>
> $$H = {\mathopen{}\left\{(\text{cat}, \text{c}), (\text{cat}, \text{t}), (\text{dog}, \text{d}), (\text{dog}, \text{o}), (\text{owl}, \text{o})\right\}\mathclose{}},$$
>
> where $w \mathrel{H} x$ means that the word $w$ has the letter $x$. So $\text{cat} \mathrel{H} \text{t}$, but $(\text{owl}, \text{t}) \notin H$. The word cat is related to two letters, and the letter o has two words related to it.
>
> The empty set and $W \times L$ itself are relations from $W$ to $L$ too: the first relates no word to any letter, and the second relates every word to every letter.

> **NOTE:**
>
> **Definition 2 (Relation)** A **relation** $\sim$ on a set $S$ ([Wikipedia contributors 2026a](#ref-wikipedia_binary_relation)) is a rule that, for each [ordered pair](https://morrison-lab.github.io/mcs/chapters/sets.html#def-ordered-pair) of elements $a, b \in S$, says whether $a \sim b$ holds (“$a$ is related to $b$”).

> **NOTE:**
>
> **Example 2 (Relations on the real numbers)** $=$, $<$ and $\le$ are relations on $\mathbb{R}$. For $<$, the pair $(2, 5)$ is related, since $2 < 5$, but the pair $(5, 2)$ is not, since $5 < 2$ is false: the order of the pair matters.

> **NOTE:**
>
> *Remark 1* (A relation on a set is a set of pairs). A relation $\sim$ on a set $S$ ([Definition 2](#def-relation)) decides, for each ordered pair $(a, b)$ of elements of $S$, whether $a \sim b$. The pairs for which it holds form the set ${\mathopen{}\left\{(a, b) \in S \times S : a \sim b\right\}\mathclose{}}$, which is a relation from $S$ to $S$ ([Definition 1](#def-binary-relation)). In the other direction, a subset $R \subseteq S \times S$ decides, for each pair, whether $a \mathrel{R} b$. So a relation on $S$ is the same as a relation from $S$ to $S$, and from here on we treat it as a subset of $S \times S$, named with a letter such as $R$ or with a symbol such as $\sim$.
>
> For example, the relation $<$ on $\mathbb{R}$ of [Example 2](#exm-relation) is the set of points $(x, y)$ of the plane with $x < y$, which are the points above the line $y = x$.

> **NOTE:**
>
> **Example 3 (Parents in a family)** Let $F = {\mathopen{}\left\{\text{Ada}, \text{Ben}, \text{Cora}, \text{Dev}, \text{Eva}\right\}\mathclose{}}$ be five people in a family, where Ada is the parent of Ben and of Cora, Ben is the parent of Dev, and Cora is the parent of Eva. The relation “is a parent of” on $F$ ([Remark 1](#rem-relation-on-set)) is the set of four pairs
>
> $$P = {\mathopen{}\left\{(\text{Ada}, \text{Ben}), (\text{Ada}, \text{Cora}), (\text{Ben}, \text{Dev}), (\text{Cora}, \text{Eva})\right\}\mathclose{}}.$$
>
> So $\text{Ben} \mathrel{P} \text{Dev}$, but $(\text{Dev}, \text{Ben}) \notin P$, since Dev is Ben’s child, not Ben’s parent.

# 2 Drawing relations

> **NOTE:**
>
> **Exercise 2 (Rock, paper, scissors)** In the game rock, paper, scissors, rock beats scissors, scissors beats paper, and paper beats rock. Write the relation “beats” on the set $G = {\mathopen{}\left\{\text{rock}, \text{paper}, \text{scissors}\right\}\mathclose{}}$ as a set of ordered pairs ([Remark 1](#rem-relation-on-set)).

> **NOTE:**
>
> *Solution 2*. Each statement “$a$ beats $b$” gives the pair $(a, b)$, with the winner first:
>
> $$B = {\mathopen{}\left\{(\text{rock}, \text{scissors}), (\text{scissors}, \text{paper}), (\text{paper}, \text{rock})\right\}\mathclose{}}.$$
>
> No element of $G$ beats itself, so no pair of $B$ has the same entry twice.

> **NOTE:**
>
> **Example 4 (The relation “beats”)** By [Solution 2](#sol-beats), the relation “beats” on $G = {\mathopen{}\left\{\text{rock}, \text{paper}, \text{scissors}\right\}\mathclose{}}$ ([Remark 1](#rem-relation-on-set)) is
>
> $$B = {\mathopen{}\left\{(\text{rock}, \text{scissors}), (\text{scissors}, \text{paper}), (\text{paper}, \text{rock})\right\}\mathclose{}}.$$
>
> So $\text{rock} \mathrel{B} \text{scissors}$, but $(\text{scissors}, \text{rock}) \notin B$, since the first entry of each pair is the winner.

> **NOTE:**
>
> **Definition 3 (Arrow diagram)** Let $R$ be a relation from a set $A$ to a set $B$ ([Definition 1](#def-binary-relation)). The **arrow diagram** of $R$ draws the elements of $A$ in one column and the elements of $B$ in another, with an arrow from $a$ to $b$ for each pair $(a, b) \in R$.

> **NOTE:**
>
> **Example 5 (An arrow diagram of words and letters)** [Figure 1](#fig-word-letters) is the arrow diagram ([Definition 3](#def-arrow-diagram)) of the relation $H$ of [Example 1](#exm-word-letters). Each of the five pairs of $H$ is one arrow. Two arrows leave cat, and two arrive at o.
>
> [![An arrow diagram with the words cat, dog and owl in a column on the left and the letters c, d, o and t in a column on the right, and arrows from cat to c, cat to t, dog to d, dog to o, and owl to o.](../images/relations-word-letters.png)](../images/relations-word-letters.png "Figure 1: The arrow diagram of the relation H from the words W to the letters L they contain.")
>
> Figure 1: The arrow diagram of the relation $H$ from the words $W$ to the letters $L$ they contain.

> **NOTE:**
>
> **Definition 4 (Directed graph of a relation)** Let $R$ be a relation on a set $A$ ([Remark 1](#rem-relation-on-set)). The **directed graph** of $R$ ([Wikipedia contributors 2026b](#ref-wikipedia_directed_graph)) draws each element of $A$ once, as a labeled point, with an arrow from $a$ to $b$ for each pair $(a, b) \in R$. A pair $(a, a)$ is drawn as an arrow that leaves $a$ and comes back to $a$.

> **NOTE:**
>
> **Example 6 (The directed graph of “beats”)** [Figure 2](#fig-beats) is the directed graph ([Definition 4](#def-relation-digraph)) of the relation $B$ of [Example 4](#exm-beats). Each element of $G$ appears once, where an arrow diagram ([Definition 3](#def-arrow-diagram)) of $B$ would draw $G$ twice, once in each column. Starting from any element and following the arrows leads around the triangle, and back to the start after three arrows.
>
> [![A directed graph with points rock, paper and scissors at the corners of a triangle, and arrows from rock to scissors, from scissors to paper, and from paper to rock.](../images/relations-beats.png)](../images/relations-beats.png "Figure 2: The directed graph of the relation “beats” on G.")
>
> Figure 2: The directed graph of the relation “beats” on $G$.

> **NOTE:**
>
> **Definition 5 (Matrix of a relation)** Let $R$ be a relation from a finite set $A$ to a finite set $B$ ([Definition: Finite set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-finite-set)), and list their elements in a chosen order as $A = {\mathopen{}\left\{a_1, \ldots, a_m\right\}\mathclose{}}$ and $B = {\mathopen{}\left\{b_1, \ldots, b_n\right\}\mathclose{}}$. The **matrix** of $R$ ([Wikipedia contributors 2026c](#ref-wikipedia_logical_matrix)) is the $m \times n$ matrix ([Definition: Matrix](https://morrison-lab.github.io/mds/linear-algebra-matrices.html#def-matrix)) $M_R$ whose entry in row $i$ and column $j$ is
>
> $$m_{ij} \stackrel{\text{def}}{=}
> \begin{cases}
> 1 & \text{if } (a_i, b_j) \in R,
> \\
> 0 & \text{if } (a_i, b_j) \notin R.
> \end{cases}$$
>
> For a relation on a set $A$, the rows and the columns list $A$ in the same order.

> **NOTE:**
>
> **Example 7 (Matrices of two relations)** List the words of $W$ in the order cat, dog, owl, and the letters of $L$ in the order c, d, o, t. The relation $H$ of [Example 1](#exm-word-letters) has the matrix ([Definition 5](#def-relation-matrix))
>
> $$M_H =
> \begin{bmatrix}
> 1 & 0 & 0 & 1
> \\
> 0 & 1 & 1 & 0
> \\
> 0 & 0 & 1 & 0
> \end{bmatrix}.$$
>
> Row 1, for cat, has a 1 in the columns for c and t, the two arrows that leave cat in [Figure 1](#fig-word-letters).
>
> List $G$ in the order rock, paper, scissors. The relation $B$ of [Example 4](#exm-beats) has the matrix
>
> $$M_B =
> \begin{bmatrix}
> 0 & 0 & 1
> \\
> 1 & 0 & 0
> \\
> 0 & 1 & 0
> \end{bmatrix}.$$
>
> Its entries on the diagonal, $m_{11}$, $m_{22}$ and $m_{33}$, are 0, since nothing beats itself. Listing the elements in another order would move the rows and columns around, but the new matrix would hold the same pairs.

# Definitions on this page

- [Definition 1 (Relation from one set to another)](#def-binary-relation)
- [Definition 2 (Relation)](#def-relation)
- [Definition 3 (Arrow diagram)](#def-arrow-diagram)
- [Definition 4 (Directed graph of a relation)](#def-relation-digraph)
- [Definition 5 (Matrix of a relation)](#def-relation-matrix)

# References

Wikipedia contributors. 2026a. *Binary Relation — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Binary_relation>.

Wikipedia contributors. 2026b. *Directed Graph — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Directed_graph>.

Wikipedia contributors. 2026c. *Logical Matrix — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Logical_matrix>.

Back to top
