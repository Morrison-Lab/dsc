# Equivalence Relations and Partitions

Code

Equivalence relations, equivalence classes, and the partitions they make

Published

Last modified: 2027-01-01 21:53:40 (PST)

> **NOTE:**
>
> Equivalence relations and equivalence classes come from Kameron Decker Harris’s Fall 2026 lecture notes on relations. The definition of a partition follows the standard one cited with it. The exercises, the examples and the proofs are new.

# 1 Equivalence relations

> **NOTE:**
>
> **Exercise 1 (Words of the same length)** Let $K = {\mathopen{}\left\{\text{if}, \text{let}, \text{cond}, \text{list}, \text{cons}, \text{define}\right\}\mathclose{}}$, six words used in Racket, and on $K$ let $a \sim b$ when the words $a$ and $b$ have the same number of letters. Which words $a \in K$ have $a \sim \text{cond}$?

> **NOTE:**
>
> *Solution 1*. The word cond has 4 letters. The words of $K$ with 4 letters are cond, list and cons, so these three are the words related to cond. The list includes cond itself, since cond has as many letters as cond.

> **NOTE:**
>
> **Definition 1 (Equivalence relation)** Let $\sim$ be a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$. The relation $\sim$ is an **[equivalence relation](https://en.wiktionary.org/wiki/equivalence_relation)** [\[1\]](#ref-wikipedia_equivalence_relation) if it is [reflexive](../chapters/relation-properties.llms.md#def-reflexive), [symmetric](../chapters/relation-properties.llms.md#def-symmetric-relation), and [transitive](../chapters/relation-properties.llms.md#def-transitive).

> **NOTE:**
>
> Trefor Bazett defines equivalence relations in [Equivalence Relations](https://www.youtube.com/watch?v=T6RUxvJR8i4) (5 min) [\[2\]](#ref-bazettdiscrete).

> **NOTE:**
>
> **Example 1 (Having the same length is an equivalence relation)** Let ${\operatorname{len}\mathopen{}\left(a\right)\mathclose{}}$ be the number of letters of the word $a$, as for the [length of a list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list-length). In [Exercise 1](#exr-same-length), $a \sim b$ when ${\operatorname{len}\mathopen{}\left(a\right)\mathclose{}} = {\operatorname{len}\mathopen{}\left(b\right)\mathclose{}}$. This [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $\sim$ is an [equivalence relation](#def-equivalence-relation).
>
> **[Reflexive](../chapters/relation-properties.llms.md#def-reflexive).** For each word $a$, ${\operatorname{len}\mathopen{}\left(a\right)\mathclose{}} = {\operatorname{len}\mathopen{}\left(a\right)\mathclose{}}$, so $a \sim a$.
>
> **[Symmetric](../chapters/relation-properties.llms.md#def-symmetric-relation).** If $a \sim b$, then ${\operatorname{len}\mathopen{}\left(a\right)\mathclose{}} = {\operatorname{len}\mathopen{}\left(b\right)\mathclose{}}$, so ${\operatorname{len}\mathopen{}\left(b\right)\mathclose{}} = {\operatorname{len}\mathopen{}\left(a\right)\mathclose{}}$, and $b \sim a$.
>
> **[Transitive](../chapters/relation-properties.llms.md#def-transitive).** If $a \sim b$ and $b \sim c$, then ${\operatorname{len}\mathopen{}\left(a\right)\mathclose{}} = {\operatorname{len}\mathopen{}\left(b\right)\mathclose{}}$ and ${\operatorname{len}\mathopen{}\left(b\right)\mathclose{}} = {\operatorname{len}\mathopen{}\left(c\right)\mathclose{}}$, so ${\operatorname{len}\mathopen{}\left(a\right)\mathclose{}} = {\operatorname{len}\mathopen{}\left(c\right)\mathclose{}}$, and $a \sim c$.

> **NOTE:**
>
> **Example 2 (Drawing “has the same length as”)** [Figure 1](#fig-same-length) draws the [equivalence relation](#def-equivalence-relation) $\sim$ of [Example 1](#exm-same-length) on the set $K$ of [Exercise 1](#exr-same-length). Each word has an arrow to itself, since $\sim$ is [reflexive](../chapters/relation-properties.llms.md#def-reflexive). Each arrow between two words has a partner pointing back, since $\sim$ is [symmetric](../chapters/relation-properties.llms.md#def-symmetric-relation).
>
> [![A directed graph on the six words if, let, list, cond, cons, and define. Every word has an arrow to itself. The words list, cond, and cons form a triangle with arrows both ways along each side. No arrow joins any other pair of words.](../images/relations-same-length-graph.svg)](../images/relations-same-length-graph.svg "Figure 1: The relation “has the same length as” on K, drawn as a directed graph.")
>
> Figure 1: The [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) “has the same length as” on $K$, drawn as a [directed graph](../chapters/relations.llms.md#def-relation-digraph).

> **NOTE:**
>
> **Example 3 (Sharing a letter is not an equivalence relation)** The [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $T$ of [Example: Words that share a letter](../chapters/relation-properties.llms.md#exm-shares-letter), “shares a letter with”, is not an [equivalence relation](#def-equivalence-relation). It is not [transitive](../chapters/relation-properties.llms.md#def-transitive), as [Example: Transitive or not](../chapters/relation-properties.llms.md#exm-transitive-or-not) shows.

> **NOTE:**
>
> **Theorem 1 (Having the same value is an equivalence relation )**  
>
> Let $f : A \to B$ be a function ([Definition 1 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)), and on $A$ let $a \sim a'$ when $f(a) = f(a')$. Then $\sim$ is an equivalence relation ([Definition 1](#def-equivalence-relation)).

> **NOTE:**
>
> *Proof*. The steps of [Example 1](#exm-same-length) work for any function in place of $\operatorname{len}$.
>
> **Reflexive.** For each $a \in A$, $f(a) = f(a)$, so $a \sim a$.
>
> **Symmetric.** If $a \sim a'$, then $f(a) = f(a')$, so $f(a') = f(a)$, and $a' \sim a$.
>
> **Transitive.** If $a \sim a'$ and $a' \sim a''$, then $f(a) = f(a')$ and $f(a') = f(a'')$, so $f(a) = f(a'')$ ([Theorem 1 in Equalities, Inequalities and Minimizers (Math for Data Science)](https://morrison-lab.github.io/mds/algebra-basics.html#thm-equal-trans)), and $a \sim a''$.

> **NOTE:**
>
> **Example 4 (Real numbers that differ by an integer)** On the [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $\mathbb{R}$, define the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $\sim$ by $x \sim y$ when $x - y$ is an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers).
>
> - $3.25 \sim 0.25$, since $3.25 - 0.25 = 3$ is an integer.
> - $0.75 \not\sim 0.25$, since $0.75 - 0.25 = 0.5$ is not an integer.

> **NOTE:**
>
> **Example 5 (An integer difference: reflexive and symmetric)** In [Example 4](#exm-integer-difference), $x \sim y$ when $x - y$ is an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers).
>
> **[Reflexive](../chapters/relation-properties.llms.md#def-reflexive).** For every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$, $x - x = 0$, which is an integer, so $x \sim x$.
>
> **[Symmetric](../chapters/relation-properties.llms.md#def-symmetric-relation).** If $x \sim y$, then $x - y = n$ for some integer $n$, so
>
> $$\begin{aligned}
> y - x
> &= -(x - y)
> && \text{(negate the difference)}
> \\
> &= -n.
> && \text{(} x - y = n \text{)}
> \end{aligned}
> \tag{1}$$
>
> The number $-n$ is an integer, so $y \sim x$.

> **NOTE:**
>
> **Example 6 (An integer difference: transitive)** In [Example 4](#exm-integer-difference), $x \sim y$ when $x - y$ is an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers).
>
> **[Transitive](../chapters/relation-properties.llms.md#def-transitive).** Suppose $x \sim y$ and $y \sim z$, so $x - y = m$ and $y - z = n$ for some integers $m$ and $n$. Then
>
> $$\begin{aligned}
> x - z
> &= (x - y) + (y - z)
> && \text{(the } y \text{ terms cancel)}
> \\
> &= m + n.
> && \text{(} x - y = m \text{ and } y - z = n \text{)}
> \end{aligned}
> \tag{2}$$
>
> The number $m + n$ is an integer, so $x \sim z$.
>
> Since $\sim$ is also [reflexive and symmetric](#exm-integer-difference-equivalence), $\sim$ is an [equivalence relation](#def-equivalence-relation).

> **NOTE:**
>
> **Example 7 (Integers with an even difference)** On the [integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers), define the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $\sim$ by $a \sim b$ when $a - b$ is [even](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd).
>
> - $7 \sim 3$, since $7 - 3 = 4$ is even.
> - $7 \not\sim 4$, since $7 - 4 = 3$ is [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd).

> **NOTE:**
>
> **Example 8 (An even difference: reflexive and symmetric)** In [Example 7](#exm-even-difference), $a \sim b$ when $a - b$ is [even](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd).
>
> **[Reflexive](../chapters/relation-properties.llms.md#def-reflexive).** For every [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) $a$, $a - a = 0 = 2 \cdot 0$, so $a \sim a$.
>
> **[Symmetric](../chapters/relation-properties.llms.md#def-symmetric-relation).** If $a \sim b$, then $a - b = 2k$ for some integer $k$, so
>
> $$\begin{aligned}
> b - a
> &= -(a - b)
> && \text{(negate the difference)}
> \\
> &= -2k
> && \text{(} a - b = 2k \text{)}
> \\
> &= 2(-k).
> && \text{(factor out } 2 \text{)}
> \end{aligned}
> \tag{3}$$
>
> The number $-k$ is an integer, so $b \sim a$.

> **NOTE:**
>
> **Example 9 (An even difference: transitive)** In [Example 7](#exm-even-difference), $a \sim b$ when $a - b$ is [even](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd).
>
> **[Transitive](../chapters/relation-properties.llms.md#def-transitive).** Suppose $a \sim b$ and $b \sim c$, so $a - b = 2j$ and $b - c = 2k$ for some [integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) $j$ and $k$. Then
>
> $$\begin{aligned}
> a - c
> &= (a - b) + (b - c)
> && \text{(the } b \text{ terms cancel)}
> \\
> &= 2j + 2k
> && \text{(} a - b = 2j \text{ and } b - c = 2k \text{)}
> \\
> &= 2(j + k).
> && \text{(distributive law)}
> \end{aligned}
> \tag{4}$$
>
> The number $j + k$ is an integer, so $a \sim c$.
>
> Since $\sim$ is also [reflexive and symmetric](#exm-equivalence-relation), $\sim$ is an [equivalence relation](#def-equivalence-relation).

> **NOTE:**
>
> - The [Equivalence Relations Exercise](https://opendsa-server.cs.vt.edu/OpenDSA/Exercises/Background/SetTFequivrel.html) in the free online textbook by OpenDSA Project Contributors [\[3\]](#ref-opendsa2026cs3) asks whether a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) on the [integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) or the rational numbers is an [equivalence relation](#def-equivalence-relation). It has hints, and it marks your answer right or wrong.

> **NOTE:**
>
> **Definition 2 (Equivalence class)** Let $\sim$ be an [equivalence relation](#def-equivalence-relation) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$, and let $a \in S$. The **[equivalence class](https://en.wiktionary.org/wiki/equivalence_class)** [\[4\]](#ref-wikipedia_equivalence_class) of $a$ is the set of elements of $S$ related to $a$:
>
> $$[a] \stackrel{\text{def}}{=}{\mathopen{}\left\{b \in S : b \sim a\right\}\mathclose{}}.$$

> **NOTE:**
>
> **Example 10 (Classes of words of the same length)** For the [equivalence relation](#def-equivalence-relation) $\sim$ of [Example 1](#exm-same-length), the [equivalence class](#def-equivalence-class) of cond is the set found in [Solution 1](#sol-same-length):
>
> $$[\text{cond}] = {\mathopen{}\left\{\text{cond}, \text{list}, \text{cons}\right\}\mathclose{}}.
> \tag{5}$$
>
> The sets $[\text{list}]$ and $[\text{cons}]$ are the same set as $[\text{cond}]$. The words if, let, and define are each alone in a class, as in $[\text{if}] = {\mathopen{}\left\{\text{if}\right\}\mathclose{}}$. So $\sim$ has four different equivalence classes.

> **NOTE:**
>
> **Example 11 (Drawing the classes of “has the same length as”)** [Figure 2](#fig-same-length-classes) draws the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $\sim$ of [Example 1](#exm-same-length) as a [directed graph](../chapters/relations.llms.md#def-relation-digraph). A dashed line goes around each of the four [classes](#def-equivalence-class) from [Example 10](#exm-equivalence-classes).
>
> [![A directed graph on the six words if, let, list, cond, cons, and define. Every word has a loop. The words list, cond, and cons form a triangle with arrows both ways along each side. No arrow joins any other pair of words. Dashed ovals enclose the four classes: if alone, let alone, define alone, and the triangle of list, cond, and cons.](../images/relations-same-length.svg)](../images/relations-same-length.svg "Figure 2: The relation “has the same length as” on K, with each of its four equivalence classes circled.")
>
> Figure 2: The [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) “has the same length as” on $K$, with each of its four [equivalence classes](#def-equivalence-class) circled.

> **NOTE:**
>
> **Example 12 (Classes of real numbers that differ by an integer)** For the [equivalence relation](#def-equivalence-relation) $\sim$ of [Example 6](#exm-integer-difference-transitive), the [equivalence class](#def-equivalence-class) of $0.25$ holds the [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $y$ for which $y - 0.25$ is an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers):
>
> $$\begin{aligned}
> [0.25]
> &= {\mathopen{}\left\{0.25 + n : n \in \mathbb{Z}\right\}\mathclose{}}
> \\
> &= {\mathopen{}\left\{\ldots, -1.75, -0.75, 0.25, 1.25, 2.25, \ldots\right\}\mathclose{}}.
> \end{aligned}
> \tag{6}$$
>
> The class $[3.25]$ is the same set, and the class $[0]$ is the set of integers.

> **NOTE:**
>
> **Example 13 (Equivalence classes of integers with an even difference)** Let $\sim$ be the [equivalence relation](#def-equivalence-relation) of [Example 9](#exm-even-difference-transitive) on the [integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers). The [equivalence class](#def-equivalence-class) $[0]$ holds the integers $b$ with $b - 0$ even, which are the [even integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd): $[0] = \mathopen{}\left\{\ldots, -4, -2, 0, 2, 4, \ldots\right\}\mathclose{}$. The class $[1]$ holds the integers $b$ with $b - 1$ even, which are the [odd integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd): $[1] = \mathopen{}\left\{\ldots, -3, -1, 1, 3, 5, \ldots\right\}\mathclose{}$. The class $[2]$ is the same [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) as $[0]$, since $2 \sim 0$.

> **NOTE:**
>
> **Theorem 2 (Related elements have the same class)** Let $\sim$ be an equivalence relation on a set $S$ ([Definition 1](#def-equivalence-relation)), and let $a, b \in S$. Then $a \sim b$ if and only if $[a] = [b]$ ([Definition 2](#def-equivalence-class)).

> **NOTE:**
>
> *Proof*. ($\Leftarrow$) Suppose $[a] = [b]$. Since $\sim$ is reflexive, $a \sim a$, so $a \in [a]$. So $a \in [b]$, which means $a \sim b$.
>
> ($\Rightarrow$) Suppose $a \sim b$. We show $[a] = [b]$ by double inclusion ([Theorem 2 in Proofs with Sets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#thm-double-inclusion)).
>
> - Let $x \in [a]$, so $x \sim a$. Since $a \sim b$ and $\sim$ is transitive, $x \sim b$, so $x \in [b]$. So $[a] \subseteq [b]$.
> - Let $x \in [b]$, so $x \sim b$. Since $\sim$ is symmetric, $a \sim b$ gives $b \sim a$, and then transitivity gives $x \sim a$, so $x \in [a]$. So $[b] \subseteq [a]$.

> **NOTE:**
>
> **Exercise 2 (Hours that look the same on a clock)** Let $H = {\mathopen{}\left\{0, 1, \ldots, 23\right\}\mathclose{}}$ be the hours of a day. On $H$, let $a \sim b$ when hours $a$ and $b$ look the same on a clock with 12 numbers. By [Theorem 1](#thm-same-value), $\sim$ is an [equivalence relation](#def-equivalence-relation).
>
> Find the [equivalence class](#def-equivalence-class) $[20]$.

> **NOTE:**
>
> *Solution 2*. Hour 20 looks like hour 8, since the clock starts over at noon and hour 20 comes 8 hours after noon. No other hour of the day looks like 8, so the [equivalence class](#def-equivalence-class) is $[20] = {\mathopen{}\left\{8, 20\right\}\mathclose{}}$.

# 2 Partitions

> **NOTE:**
>
> **Exercise 3 (Grouping words by their first letter)** Split the words of the set $K$ of [Exercise 1](#exr-same-length) into groups, so that each word is in exactly one group, and two words are in the same group exactly when they start with the same letter. List the groups.

> **NOTE:**
>
> *Solution 3*. The first letters are i, l, c and d, which give four groups:
>
> $${\mathopen{}\left\{\text{if}\right\}\mathclose{}}, \quad {\mathopen{}\left\{\text{let}, \text{list}\right\}\mathclose{}}, \quad {\mathopen{}\left\{\text{cond}, \text{cons}\right\}\mathclose{}}, \quad {\mathopen{}\left\{\text{define}\right\}\mathclose{}}.$$
>
> Every word of $K$ is in one of them, and no word is in two, as the boxes of [Figure 3](#fig-first-letter-groups) show.
>
> [![The six words if, let, list, cond, cons, and define in a row. Four outlined boxes hold them: if alone, let with list, cond with cons, and define alone. No two boxes overlap, and every word is in a box.](../images/relations-partition-first-letter.svg)](../images/relations-partition-first-letter.svg "Figure 3: The words of K in four groups, one for each first letter.")
>
> Figure 3: The words of $K$ in four groups, one for each first letter.

> **NOTE:**
>
> **Definition 3 (Partition of a set)** Let $S$ be a set. A **partition** of $S$ [\[5\]](#ref-wikipedia_partition_of_a_set) is a collection $\mathcal{C}$ ([Definition 13 in Subsets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-collection)) of subsets of $S$ such that
>
> - every set in $\mathcal{C}$ is nonempty;
> - any two different sets in $\mathcal{C}$ are disjoint: their intersection ([Definition 3 in Set Operations (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection)) is empty;
> - every element of $S$ is in some set in $\mathcal{C}$.
>
> So each element of $S$ is in exactly one set in $\mathcal{C}$.

> **NOTE:**
>
> **Example 14 (Partitions and collections that are not partitions)**  
>
> - The four groups of [Solution 3](#sol-first-letter) are a [partition](#def-set-partition) of $K$.
> - The collection ${\mathopen{}\left\{{\mathopen{}\left\{\text{if}, \text{let}\right\}\mathclose{}}, {\mathopen{}\left\{\text{let}, \text{list}, \text{cond}, \text{cons}, \text{define}\right\}\mathclose{}}\right\}\mathclose{}}$ is not a partition of $K$, since let is in both of its sets.
> - The collection ${\mathopen{}\left\{{\mathopen{}\left\{\text{if}\right\}\mathclose{}}, {\mathopen{}\left\{\text{let}, \text{list}\right\}\mathclose{}}, {\mathopen{}\left\{\text{cond}, \text{cons}\right\}\mathclose{}}\right\}\mathclose{}}$ is not a partition of $K$, since define is in none of its sets.
> - The set of [even integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd) and the set of [odd integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd) form a partition of $\mathbb{Z}$, since every integer is even or odd, and none is both.

> **NOTE:**
>
> **Example 15 (Drawing two collections that are not partitions)** [Figure 4](#fig-set-partition) draws the two collections of [Example 14](#exm-set-partition) that are not [partitions](#def-set-partition) of $K$. In [Figure 4 (a)](#fig-set-partition-overlap), let is in two boxes. In [Figure 4 (b)](#fig-set-partition-gap), define is in no box.
>
> [![The six words if, let, list, cond, cons, and define in a row. A solid box holds if and let. A dashed box holds let, list, cond, cons, and define, so the two boxes overlap at let.](../images/relations-partition-overlap.svg)](../images/relations-partition-overlap.svg "Figure 4 (a): The sets overlap: let is in both boxes.")
>
> \(a\) The sets overlap: let is in both boxes.
>
> [![The same six words. Three boxes hold if alone, let with list, and cond with cons. The word define stands outside every box, labeled in no set.](../images/relations-partition-gap.svg)](../images/relations-partition-gap.svg "Figure 4 (b): The sets leave a gap: define is in no box.")
>
> \(b\) The sets leave a gap: define is in no box.
>
> Figure 4: Two collections of subsets of the set $K$ of words that are not [partitions](#def-set-partition) of $K$.

> **NOTE:**
>
> **Theorem 3 (Equivalence classes form a partition)** Let $\sim$ be an equivalence relation on a set $S$ ([Definition 1](#def-equivalence-relation)). Then the collection of the different equivalence classes $[a]$, for $a \in S$ ([Definition 2](#def-equivalence-class)), is a partition of $S$ ([Definition 3](#def-set-partition)).

> **NOTE:**
>
> *Proof*. Each class $[a]$ is a subset of $S$, by [Definition 2](#def-equivalence-class). We check the three conditions of [Definition 3](#def-set-partition).
>
> **Nonempty.** Since $\sim$ is reflexive, $a \sim a$, so $a \in [a]$.
>
> **Different classes are disjoint.** Let $[a]$ and $[b]$ be two classes that share an element $x$. Then $x \sim a$ and $x \sim b$. Since $\sim$ is symmetric, $a \sim x$, and since $\sim$ is transitive, $a \sim b$. So $[a] = [b]$, by [Theorem 2](#thm-related-classes). So two different classes share no element.
>
> **Every element is in a class.** Each $a \in S$ is in its own class $[a]$, as in the first step.

> **NOTE:**
>
> **Theorem 4 (A partition gives an equivalence relation)** Let $\mathcal{C}$ be a partition of a set $S$ ([Definition 3](#def-set-partition)), and on $S$ let $a \sim b$ when $a$ and $b$ are in the same set in $\mathcal{C}$. Then $\sim$ is an equivalence relation ([Definition 1](#def-equivalence-relation)), and its equivalence classes ([Definition 2](#def-equivalence-class)) are exactly the sets in $\mathcal{C}$.

> **NOTE:**
>
> *Proof*. **Reflexive.** Each $a \in S$ is in some set in $\mathcal{C}$, so $a$ and $a$ are in the same set, and $a \sim a$.
>
> **Symmetric.** If $a$ and $b$ are in the same set in $\mathcal{C}$, then so are $b$ and $a$.
>
> **Transitive.** Suppose $a \sim b$ and $b \sim c$: $a$ and $b$ are in a set $X \in \mathcal{C}$, and $b$ and $c$ are in a set $Y \in \mathcal{C}$. Then $b \in X \cap Y$. Different sets in $\mathcal{C}$ are disjoint, so $X = Y$, and $a$ and $c$ are both in $X$, so $a \sim c$.
>
> **Each class is a set in** $\mathcal{C}$. Let $a \in S$, and let $X$ be the set in $\mathcal{C}$ that holds $a$. An element $b$ has $b \sim a$ exactly when $b$ is in the set that holds $a$, which is $X$. So $[a] = X$.
>
> **Each set in** $\mathcal{C}$ is a class. Let $X \in \mathcal{C}$. Since $X$ is nonempty, it holds some element $a$, and then $X = [a]$, by the previous step.

> **NOTE:**
>
> **Theorem 5 (Fundamental theorem of equivalence relations)** Let $S$ be a set. The equivalence classes of an equivalence relation on $S$ form a partition of $S$ ([Theorem 3](#thm-classes-partition)), and every partition of $S$ is the collection of classes of exactly one equivalence relation on $S$ ([Definition 1](#def-equivalence-relation), [Definition 3](#def-set-partition)). So equivalence relations on $S$ and partitions of $S$ match up one to one.

> **NOTE:**
>
> *Proof*. The first part is [Theorem 3](#thm-classes-partition).
>
> Let $\mathcal{C}$ be a partition of $S$. By [Theorem 4](#thm-partition-equivalence), the relation “$a$ and $b$ are in the same set in $\mathcal{C}$” is an equivalence relation whose classes are exactly the sets in $\mathcal{C}$. So at least one equivalence relation has $\mathcal{C}$ as its classes.
>
> For uniqueness, let $\sim$ be any equivalence relation on $S$ whose classes are exactly the sets in $\mathcal{C}$, and let $a, b \in S$. By [Theorem 2](#thm-related-classes), $a \sim b$ if and only if $[a] = [b]$. Since $\sim$ is reflexive, $a \in [a]$, and $[a]$ is a set in $\mathcal{C}$. The sets in $\mathcal{C}$ are disjoint, so $[a]$ is the only set in $\mathcal{C}$ that holds $a$. Likewise, $[b]$ is the only set in $\mathcal{C}$ that holds $b$, so $[a] = [b]$ exactly when $a$ and $b$ are in the same set in $\mathcal{C}$. So $\sim$ relates the same pairs as the relation of [Theorem 4](#thm-partition-equivalence), and the two are the same relation.

> **NOTE:**
>
> **Example 16 (Sorting the integers by remainder modulo 3)**  
>
> By [Theorem 1 in Divisibility (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/divisibility.html#thm-quotient-remainder), every [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) has exactly one [remainder](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-remainder) modulo $3$, and it is $0$, $1$, or $2$. So the sets
>
> $$\begin{aligned}
> R_0 &= \mathopen{}\left\{\ldots, -6, -3, 0, 3, 6, \ldots\right\}\mathclose{}, \\
> R_1 &= \mathopen{}\left\{\ldots, -5, -2, 1, 4, 7, \ldots\right\}\mathclose{}, \\
> R_2 &= \mathopen{}\left\{\ldots, -4, -1, 2, 5, 8, \ldots\right\}\mathclose{}
> \end{aligned}
> \tag{7}$$
>
> of the integers with remainder $0$, $1$, and $2$ form a [partition](#def-set-partition) of the integers.

> **NOTE:**
>
> **Example 17 (Drawing the three classes of congruence modulo 3)** [Figure 5](#fig-mod-three-classes) puts each integer from $-6$ to $8$ in the row of its set from [Example 16](#exm-congruence-mod-three-classes).
>
> [![Three rows of integers, labeled R0, R1, and R2, each in its own outlined box. Each integer from -6 to 8 sits in exactly one row, lined up with its place on the number line. R0 holds -6, -3, 0, 3, and 6. R1 holds -5, -2, 1, 4, and 7. R2 holds -4, -1, 2, 5, and 8. Each row ends with an ellipsis on both sides, since it goes on forever.](../images/relations-mod-three.svg)](../images/relations-mod-three.svg "Figure 5: The integers from -6 to 8, each in the one set R_0, R_1, or R_2 that holds it.")
>
> Figure 5: The integers from $-6$ to $8$, each in the one set $R_0$, $R_1$, or $R_2$ that holds it.

> **NOTE:**
>
> **Example 18 (Congruence modulo 3 is an equivalence relation)** Two [integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) are [congruent modulo](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-congruence) $3$ exactly when they have the same [remainder](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-remainder) modulo $3$, that is, when they are in the same one of the sets $R_0$, $R_1$, and $R_2$ of [Example 16](#exm-congruence-mod-three-classes). The [Fundamental theorem of equivalence relations](#thm-fundamental-equivalence) then says that congruence modulo $3$ is the only [equivalence relation](#def-equivalence-relation) whose [classes](#def-equivalence-class) are $R_0$, $R_1$, and $R_2$:
>
> $$[0] = R_0, \quad [1] = R_1, \quad [2] = R_2.
> \tag{8}$$

> **NOTE:**
>
> **Example 19 (Starting with the same letter)** By [Theorem 4](#thm-partition-equivalence), the partition of $K$ in [Solution 3](#sol-first-letter) gives the equivalence relation “starts with the same letter as”, whose equivalence classes are the four groups. For example, $[\text{let}] = {\mathopen{}\left\{\text{let}, \text{list}\right\}\mathclose{}}$. By [Theorem 3](#thm-classes-partition), the relation “has the same length as” of [Example 1](#exm-same-length) gives the partition of $K$ into its four classes from [Example 10](#exm-equivalence-classes), which is a different partition of the same set.

> **NOTE:**
>
> **Example 20 (Drawing two partitions of the same set)** [Figure 6](#fig-two-partitions) draws the two [partitions](#def-set-partition) of [Example 19](#exm-first-letter) side by side. [Figure 6 (a)](#fig-two-partitions-letter) puts let in a box with list. [Figure 6 (b)](#fig-two-partitions-length) puts let in a box of its own, and list, cond, and cons in one box.
>
> [![The six words if, let, list, cond, cons, and define in a row, in four boxes: if alone, let with list, cond with cons, and define alone.](../images/relations-partition-first-letter.svg)](../images/relations-partition-first-letter.svg "Figure 6 (a): The classes of “starts with the same letter as”.")
>
> \(a\) The classes of “starts with the same letter as”.
>
> [![The same six words in four boxes: if alone, let alone, define alone, and list, cond, and cons together.](../images/relations-partition-length.svg)](../images/relations-partition-length.svg "Figure 6 (b): The classes of “has the same length as”.")
>
> \(b\) The classes of “has the same length as”.
>
> Figure 6: Two [partitions](#def-set-partition) of the set $K$ of words, each from its own [equivalence relation](#def-equivalence-relation). Both have four sets, but only if and define are alone in both.

# Definitions on this page

- [Definition 1 (Equivalence relation)](#def-equivalence-relation)
- [Definition 2 (Equivalence class)](#def-equivalence-class)
- [Definition 3 (Partition of a set)](#def-set-partition)

# References

\[1\]

Wikipedia contributors, “Equivalence relation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Equivalence_relation>

\[2\]

T. Bazett, “Discrete math (full course: Sets, logic, proofs, probability, graph theory, etc).” YouTube playlist. Available: <https://www.youtube.com/playlist?list=PLHXZ9OQGMqxersk8fUxiUMSIx0DBqsKZS>

\[3\]

OpenDSA Project Contributors, “CS3 data structures & algorithms.” 2026. Available: <https://opendsa-server.cs.vt.edu/OpenDSA/Books/CS3/html/>

\[4\]

Wikipedia contributors, “Equivalence class — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Equivalence_class>

\[5\]

Wikipedia contributors, “Partition of a set — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Partition_of_a_set>

Back to top
