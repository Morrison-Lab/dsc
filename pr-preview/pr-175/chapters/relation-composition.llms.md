# Inverses and Composition of Relations

Code

The inverse of a relation, composing relations, and the powers of a relation

Published

Last modified: 2026-12-31 14:49:07 (PST)

> **NOTE:**
>
> These come from Kameron Decker Harris’s Fall 2026 lecture notes on relations:
>
> - the inverse of a relation, and the powers of a relation;
> - the powers of a relation whose arrows go around a cycle, adapted here from a cycle of four elements to rock, paper, scissors.
>
> The definition of the composition of relations follows the standard one cited with it. The exercises, the other examples and the proofs are new.

# 1 Inverse relations

> **NOTE:**
>
> **Definition 1 (Inverse relation (converse relation))** Let $R$ be a relation from a set $A$ to a set $B$ ([Definition: Relation from one set to another](../chapters/relations.llms.md#def-binary-relation)). The **inverse** of $R$ [\[1\]](#ref-wikipedia_converse_relation) (also called the **converse** of $R$) is the relation from $B$ to $A$ that reverses each pair of $R$:
>
> $$R^{-1} \stackrel{\text{def}}{=}{\mathopen{}\left\{(b, a) : (a, b) \in R\right\}\mathclose{}}.$$

> **NOTE:**
>
> Trefor Bazett defines the inverse of a relation in [Relations and their Inverses](https://www.youtube.com/watch?v=cQiyDUiIcOQ) (3 min) [\[2\]](#ref-bazettdiscrete).

> **NOTE:**
>
> **Example 1 (Reversing pairs)**  
>
> - The [inverse](#def-inverse-relation) of the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent) is the relation “is a [child](https://en.wiktionary.org/wiki/child) of”,
>
>   $${P^{-1}} = {\mathopen{}\left\{(\text{Ben}, \text{Ada}), (\text{Cora}, \text{Ada}), (\text{Dev}, \text{Ben}), (\text{Eva}, \text{Cora})\right\}\mathclose{}}.
>   \tag{1}$$
>
> - The inverse of the relation $H$ of [Example: Words and their letters](../chapters/relations.llms.md#exm-word-letters) is the [relation from](../chapters/relations.llms.md#def-binary-relation) $L$ to $W$ in which ${x} \mathrel{{H^{-1}}} {w}$ when the letter $x$ appears in the word $w$. Two of its [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) are $(\text{o}, \text{dog})$ and $(\text{o}, \text{owl})$.

> **NOTE:**
>
> **Example 2 (Drawing a relation and its inverse)**  
>
> [Figure 1](#fig-inverse-relation) draws the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent) and its [inverse](#def-inverse-relation) ${P^{-1}}$ of [Example 1](#exm-inverse-parent). Each arrow of [Figure 1 (a)](#fig-inverse-relation-p) is reversed in [Figure 1 (b)](#fig-inverse-relation-inv): the arrow from Ada to Ben becomes an arrow from Ben to Ada.
>
> [![Arrow diagram from F to F, both columns listing Ada, Ben, Cora, Dev, and Eva. Ada has arrows to Ben and to Cora, Ben has an arrow to Dev, and Cora has an arrow to Eva.](../images/relations-parent.svg)](../images/relations-parent.svg "Figure 1 (a): The relation P, “is a parent of”.")
>
> \(a\) The relation $P$, “is a parent of”.
>
> [![Arrow diagram from F to F, both columns listing Ada, Ben, Cora, Dev, and Eva. Ben and Cora each have an arrow to Ada, Dev has an arrow to Ben, and Eva has an arrow to Cora.](../images/relations-parent-inverse.svg)](../images/relations-parent-inverse.svg "Figure 1 (b): Its inverse {P^{-1}}, “is a child of”.")
>
> \(b\) Its inverse ${P^{-1}}$, “is a child of”.
>
> Figure 1: A [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) and its [inverse](#def-inverse-relation).

> **NOTE:**
>
> **Example 3 (The inverse of “beats”)** The [inverse](#def-inverse-relation) of the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) is “is beaten by”. Its [directed graph](../chapters/relations.llms.md#def-relation-digraph) is [Figure](../chapters/relations.llms.md#fig-beats) with every arrow reversed. Its [matrix](../chapters/relations.llms.md#def-relation-matrix) is the [transpose](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-transpose) of $M_B$ from [Example: The matrix of “beats”](../chapters/relations.llms.md#exm-relation-matrix):
>
> $$M_{{B^{-1}}} =
> \begin{bmatrix}
> 0 & 1 & 0
> \\
> 0 & 0 & 1
> \\
> 1 & 0 & 0
> \end{bmatrix}.
> \tag{2}$$

> **NOTE:**
>
> **Exercise 1 (Reversing “teaches”)** Kim teaches logic and music, and Lee teaches music. As a set of pairs, this [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) from teachers to courses is
>
> $$T = {\mathopen{}\left\{(\text{Kim}, \text{logic}), (\text{Kim}, \text{music}), (\text{Lee}, \text{music})\right\}\mathclose{}}.
> \tag{3}$$
>
> Find the pairs of the [inverse](#def-inverse-relation) ${T^{-1}}$.

> **NOTE:**
>
> *Solution 1*. Reverse each pair:
>
> $${T^{-1}} = {\mathopen{}\left\{(\text{logic}, \text{Kim}), (\text{music}, \text{Kim}), (\text{music}, \text{Lee})\right\}\mathclose{}}.
> \tag{4}$$
>
> The [inverse](#def-inverse-relation) is the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) “is taught by”, from courses to teachers.

> **NOTE:**
>
> **Theorem 1 (Symmetric relations are their own inverses)** Let $R$ be a relation on a set $S$ ([Remark: A relation on a set is a set of pairs](../chapters/relations.llms.md#rem-relation-on-set)). Then $R$ is symmetric ([Definition: Symmetric relation](../chapters/relation-properties.llms.md#def-symmetric-relation)) if and only if $R^{-1} = R$ ([Definition 1](#def-inverse-relation)).

> **NOTE:**
>
> *Proof*. ($\Rightarrow$) Suppose $R$ is symmetric. We show $R^{-1} = R$ by double inclusion ([Theorem 2 in Proofs with Sets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#thm-double-inclusion)).
>
> - Let $(a, b) \in R^{-1}$. Then $(b, a) \in R$, by the definition of $R^{-1}$. Since $R$ is symmetric, $(a, b) \in R$. So $R^{-1} \subseteq R$.
> - Let $(a, b) \in R$. Since $R$ is symmetric, $(b, a) \in R$, so $(a, b) \in R^{-1}$, by the definition of $R^{-1}$. So $R \subseteq R^{-1}$.
>
> ($\Leftarrow$) Suppose $R^{-1} = R$, and let $a \mathrel{R} b$. Then $(b, a) \in R^{-1}$, by the definition of $R^{-1}$, and $R^{-1} = R$, so $b \mathrel{R} a$. So $R$ is symmetric.

# 2 Composition of relations

> **NOTE:**
>
> **Exercise 2 (Grandparents)** In the family of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent), a person $a$ is a grandparent of a person $c$ when $a$ is a parent of some person $b$ who is a parent of $c$. List the pairs $(a, c)$ of people in $F$ for which $a$ is a grandparent of $c$.

> **NOTE:**
>
> *Solution 2*. Follow two pairs of $P$ in a row, where the second entry of the first pair is the first entry of the second:
>
> - $(\text{Ada}, \text{Ben})$ and then $(\text{Ben}, \text{Dev})$ give $(\text{Ada}, \text{Dev})$;
> - $(\text{Ada}, \text{Cora})$ and then $(\text{Cora}, \text{Eva})$ give $(\text{Ada}, \text{Eva})$.
>
> No other two pairs chain together, since Dev and Eva are nobody’s parent in $F$. So the pairs are $(\text{Ada}, \text{Dev})$ and $(\text{Ada}, \text{Eva})$.

> **NOTE:**
>
> **Definition 2 (Composition of relations)** Let $R$ be a relation from a set $A$ to a set $B$, and $Q$ a relation from $B$ to a set $E$ ([Definition: Relation from one set to another](../chapters/relations.llms.md#def-binary-relation)). The **composition** of $R$ and $Q$ [\[3\]](#ref-wikipedia_composition_of_relations) is the relation from $A$ to $E$
>
> $$Q \circ R \stackrel{\text{def}}{=}{\mathopen{}\left\{(a, e) \in A \times E : a \mathrel{R} b \text{ and } b \mathrel{Q} e \text{ for some } b \in B\right\}\mathclose{}}.$$
>
> The relation used first, $R$, is written on the right.

> **NOTE:**
>
> **Example 4 (Grandparents as a composition)** The grandparent [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) of [Exercise 2](#exr-grandparent) is the [composition](#def-relation-composition) of the relation $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent) with itself:
>
> $$P \circ P = {\mathopen{}\left\{(\text{Ada}, \text{Dev}), (\text{Ada}, \text{Eva})\right\}\mathclose{}}.
> \tag{5}$$

> **NOTE:**
>
> **Example 5 (Following two arrows)**  
>
> [Figure 2 (a)](#fig-relation-composition-chain) draws $P$ twice in a row. Its two thick orange routes cross both steps: Ada to Ben to Dev, and Ada to Cora to Eva. [Figure 2 (b)](#fig-relation-composition-result) draws the pairs they give, so [Figure 2](#fig-relation-composition) shows both steps of $P \circ P$ ([Example 4](#exm-relation-composition)).
>
> [![Three columns, each listing Ada, Ben, Cora, Dev, and Eva, with the arrows of P from the first column to the second and from the second to the third. The arrows from Ada to Ben and Cora, and then from Ben to Dev and Cora to Eva, are thick and orange.](../images/relations-parent-chain.svg)](../images/relations-parent-chain.svg "Figure 2 (a): P followed by P.")
>
> \(a\) $P$ followed by $P$.
>
> [![Arrow diagram from F to F, both columns listing Ada, Ben, Cora, Dev, and Eva, with arrows from Ada to Dev and from Ada to Eva.](../images/relations-grandparent.svg)](../images/relations-grandparent.svg "Figure 2 (b): The composition P \circ P.")
>
> \(b\) The composition $P \circ P$.
>
> Figure 2: The grandparent [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) as two steps of $P$.

> **NOTE:**
>
> *Remark 1* (Only two routes cross both steps). A pair of $P \circ P$ needs two arrows in a row, from the left column of [Figure 2 (a)](#fig-relation-composition-chain) to its right column. Every other route stops in the middle column, at Dev or Eva, because Dev and Eva have no children in $F$.

> **NOTE:**
>
> **Example 6 (Having a parent in common)** Let $P$ be the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) “is a [parent](https://en.wiktionary.org/wiki/parent) of” of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent), and ${P^{-1}}$ its [inverse](#def-inverse-relation) from [Example 1](#exm-inverse-parent). In the [composition](#def-relation-composition) $P \circ {P^{-1}}$, a person $a$ is related to $c$ when some $b$ has ${a} \mathrel{{P^{-1}}} {b}$ and ${b} \mathrel{P} {c}$, that is, when $b$ is a parent of $a$ and of $c$. So $P \circ {P^{-1}}$ is the relation “has a parent in common with”:
>
> $$\begin{aligned}
> P \circ {P^{-1}}
> = \{&(\text{Ben}, \text{Ben}), (\text{Ben}, \text{Cora}), (\text{Cora}, \text{Ben}), (\text{Cora}, \text{Cora}), \\
> &(\text{Dev}, \text{Dev}), (\text{Eva}, \text{Eva})\}.
> \end{aligned}
> \tag{6}$$
>
> Ada is in no [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair), since her parents are not in the set $F$ of people.

> **NOTE:**
>
> **Exercise 3 (Two bus rides in a row)** Four buses each make one trip: from the library to the station, from the station to the campus, from the station to the museum, and from the campus to the library. Let $R$ be the [relation](../chapters/relations.llms.md#rem-relation-on-set) on these four places with $(a, b) \in R$ when a bus goes from $a$ to $b$.
>
> Find the pairs of $R \circ R$, the [composition](#def-relation-composition) of $R$ with itself.

> **NOTE:**
>
> *Solution 3*. Follow each bus with every bus that starts where the first one arrives, and sort the results by the stop in the middle:
>
> - the station: $(\text{library}, \text{campus})$ and $(\text{library}, \text{museum})$
> - the campus: $(\text{station}, \text{library})$
> - the library: $(\text{campus}, \text{station})$
>
> No bus starts at the museum, so the [composition](#def-relation-composition) $R \circ R$ has only these four pairs.

> **NOTE:**
>
> **Definition 3 (Power of a relation)** Let $R$ be a relation on a set $S$ ([Remark: A relation on a set is a set of pairs](../chapters/relations.llms.md#rem-relation-on-set)). The **powers** of $R$ are the relations $R^n$ on $S$, for integers $n \ge 1$, given by the recursive definition ([Definition 1 in Recursion (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-definition))
>
> - base case: $R^1 = R$;
> - recursive rule: $R^{n + 1} = R^n \circ R$ for $n \ge 1$ ([Definition 2](#def-relation-composition)).

> **NOTE:**
>
> **Example 7 (The square of “beats”)** For the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats), the [power](#def-relation-power) $B^2 = B \circ B$ relates $a$ to $c$ when $a$ beats something that beats $c$:
>
> $$B^2 = {\mathopen{}\left\{(\text{rock}, \text{paper}), (\text{scissors}, \text{rock}), (\text{paper}, \text{scissors})\right\}\mathclose{}}.
> \tag{7}$$
>
> So $B^2$ is the [inverse](#def-inverse-relation) ${B^{-1}}$ of [Example 3](#exm-inverse-relation).

> **NOTE:**
>
> **Example 8 (The higher powers of “beats”)** For the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats), the [power](#def-relation-power) $B^3 = B^2 \circ B$ relates each [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) to itself:
>
> $$B^3 = {\mathopen{}\left\{(\text{rock}, \text{rock}), (\text{paper}, \text{paper}), (\text{scissors}, \text{scissors})\right\}\mathclose{}}.
> \tag{8}$$
>
> The reason is that following three arrows of [Figure](../chapters/relations.llms.md#fig-beats) leads back to the start. The next power, $B^3 \circ B$, is $B$ again, so the powers of $B$ repeat after every three steps.

> **NOTE:**
>
> **Example 9 (Powers of “is a parent of”)** For the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent), the [power](#def-relation-power) $P^2$ is the grandparent relation of [Example 4](#exm-relation-composition). The power $P^3$ is empty, since no one in the family $F$ has a great-grandchild in $F$:
>
> $$P^3 = \emptyset.
> \tag{9}$$

> **NOTE:**
>
> **Theorem 2 (Transitive relations contain their squares)** Let $R$ be a relation on a set $S$ ([Remark: A relation on a set is a set of pairs](../chapters/relations.llms.md#rem-relation-on-set)). Then $R$ is transitive ([Definition: Transitive relation](../chapters/relation-properties.llms.md#def-transitive)) if and only if $R^2 \subseteq R$ ([Definition 3](#def-relation-power)).

> **NOTE:**
>
> *Proof*. ($\Rightarrow$) Suppose $R$ is transitive, and let $(a, c) \in R^2 = R \circ R$. By the definition of composition ([Definition 2](#def-relation-composition)), $a \mathrel{R} b$ and $b \mathrel{R} c$ for some $b \in S$. Since $R$ is transitive, $a \mathrel{R} c$. So $R^2 \subseteq R$ ([Definition 1 in Subsets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset)).
>
> ($\Leftarrow$) Suppose $R^2 \subseteq R$, and let $a \mathrel{R} b$ and $b \mathrel{R} c$. Then $(a, c) \in R \circ R = R^2$, by the definition of composition, so $(a, c) \in R$. So $R$ is transitive.

> **NOTE:**
>
> **Example 10 (Checking transitivity with a square)**  
>
> - For the relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats), $B^2 = B^{-1}$ by [Example 7](#exm-relation-power), and $B^2$ has no pair in common with $B$. So $B^2 \not\subseteq B$, and $B$ is not transitive, by [Theorem 2](#thm-transitive-composition), as [Solution](../chapters/relation-properties.llms.md#sol-beats-transitive) found.
> - For the relation $T$ of [Example: Words that share a letter](../chapters/relation-properties.llms.md#exm-shares-letter), $T^2$ holds $(\text{cat}, \text{dog})$, since $\text{cat} \mathrel{T} \text{cow}$ and $\text{cow} \mathrel{T} \text{dog}$. That pair is not in $T$, so $T$ is not transitive.

> **NOTE:**
>
> **Example 11 (Drawing a relation and its square)**  
>
> [Figure 3](#fig-beats-square) draws the arrows of $B^2$ dashed on the [directed graph](../chapters/graphs.llms.md#def-directed-graph) of $B$ from [Figure](../chapters/relations.llms.md#fig-beats). Each dashed arrow points the opposite way from a solid one. The reason is that $B^2 = {B^{-1}}$ ([Example 7](#exm-relation-power)). No dashed arrow lies on a solid one. So $B^2 \not\subseteq B$, which is why $B$ is not [transitive](../chapters/relation-properties.llms.md#def-transitive) ([Example 10](#exm-transitive-composition)).
>
> [![Directed graph on rock, paper, and scissors. Solid black arrows go from rock to scissors, scissors to paper, and paper to rock. Dashed orange arrows go the other way: rock to paper, paper to scissors, and scissors to rock.](../images/relations-beats-square.svg)](../images/relations-beats-square.svg "Figure 3: The relation B, solid, and B^2, dashed.")
>
> Figure 3: The relation $B$, solid, and $B^2$, dashed.

> **NOTE:**
>
> **Exercise 4 (Testing the bus relation with its square)** Let $R$ be the bus [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) of [Exercise 3](#exr-bus-stops). In the [notation for powers](#def-relation-power), $R \circ R$ is $R^2$.
>
> Explain, using $R^2$, whether $R$ is [transitive](../chapters/relation-properties.llms.md#def-transitive).

> **NOTE:**
>
> *Solution 4*. $R$ is not [transitive](../chapters/relation-properties.llms.md#def-transitive). By [Theorem 2](#thm-transitive-composition), $R$ is transitive exactly when $R^2 \subseteq R$. By [Solution 3](#sol-bus-stops), $(\text{library}, \text{campus}) \in R^2$. But no bus goes from the library to the campus, so $(\text{library}, \text{campus}) \notin R$.

# Definitions on this page

- [Definition 1 (Inverse relation (converse relation))](#def-inverse-relation)
- [Definition 2 (Composition of relations)](#def-relation-composition)
- [Definition 3 (Power of a relation)](#def-relation-power)

# References

\[1\]

Wikipedia contributors, “Converse relation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Converse_relation>

\[2\]

T. Bazett, “Discrete math (full course: Sets, logic, proofs, probability, graph theory, etc).” YouTube playlist. Available: <https://www.youtube.com/playlist?list=PLHXZ9OQGMqxersk8fUxiUMSIx0DBqsKZS>

\[3\]

Wikipedia contributors, “Composition of relations — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Composition_of_relations>

Back to top
