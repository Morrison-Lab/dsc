# Properties of Relations

Code

Reflexive, symmetric, antisymmetric and transitive relations, and checking them in Racket

Published

Last modified: 2026-12-30 22:31:40 (PST)

> **NOTE:**
>
> Reading reflexivity and symmetry from a matrix or a directed graph comes from Kameron Decker Harris’s Fall 2026 lecture notes on relations. The definition of an antisymmetric relation follows the standard one cited with it. The exercises, the other examples, the Racket functions and the proofs are new.

# 1 Rules that a relation may follow

> **NOTE:**
>
> **Exercise 1 (Does rock beat paper?)** In the relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats), rock beats scissors and scissors beats paper. Does rock beat paper?

> **NOTE:**
>
> *Solution 1*. No. The pair $(\text{rock}, \text{paper})$ is not in $B$. Paper beats rock, not the other way around. So for $B$, “$a$ beats $b$ and $b$ beats $c$” does not guarantee “$a$ beats $c$”. The properties on this page are rules of this kind, which a relation may or may not follow.

> **NOTE:**
>
> **Example 1 (Words that share a letter)** Let $V = {\mathopen{}\left\{\text{cat}, \text{cow}, \text{dog}, \text{pig}\right\}\mathclose{}}$, and on $V$ let $a \mathrel{T} b$ when the words $a$ and $b$ have at least one letter in common ([Remark: A relation on a set is a set of pairs](../chapters/relations.llms.md#rem-relation-on-set)). For example, $\text{cat} \mathrel{T} \text{cow}$, since both have a c, and $\text{cow} \mathrel{T} \text{dog}$, since both have an o, but $(\text{cat}, \text{dog}) \notin T$. [Figure 1](#fig-shares-letter) is the directed graph ([Definition: Directed graph of a relation](../chapters/relations.llms.md#def-relation-digraph)) of $T$. Each word has a letter in common with itself, so each point has an arrow that comes back to it.
>
> [![A directed graph with points cat, cow, dog and pig in a row, where each point has an arrow back to itself and arrows go both ways between cat and cow, between cow and dog, and between dog and pig.](../images/relations-shares-letter.png)](../images/relations-shares-letter.png "Figure 1: The directed graph of the relation “shares a letter with” on V.")
>
> Figure 1: The directed graph of the relation “shares a letter with” on $V$.

# 2 Reflexive relations

> **NOTE:**
>
> **Definition 1 (Reflexive relation)** Let $\sim$ be a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$. The relation $\sim$ is **reflexive** [\[1\]](#ref-wikipedia_reflexive_relation) if $a \sim a$ for every $a \in S$.

> **NOTE:**
>
> **Example 2 (Reflexive or not)**  
>
> - The relation $T$ of [Example 1](#exm-shares-letter) is reflexive ([Definition 1](#def-reflexive)), since every word of $V$ has a letter in common with itself.
> - The relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) is not reflexive, since rock does not beat rock.
> - The relation $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent) is not reflexive, since Ada is not her own parent.

> **NOTE:**
>
> **Example 3 (Reflexive and non-reflexive relations on the real numbers)** On $\mathbb{R}$, the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $=$ is [reflexive](#def-reflexive), since $a = a$ for every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $a$. The relation $\le$ is also reflexive, since $a \le a$ for every real number $a$. The relation $<$ is not reflexive, since $2 < 2$ is false.

# 3 Symmetric and antisymmetric relations

> **NOTE:**
>
> **Definition 2 (Symmetric relation)** Let $\sim$ be a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$. The relation $\sim$ is **symmetric** [\[2\]](#ref-wikipedia_symmetric_relation) if, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a, b \in S$, $a \sim b$ [implies](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implies) $b \sim a$.

> **NOTE:**
>
> **Example 4 (Symmetric or not)**  
>
> - The relation $T$ of [Example 1](#exm-shares-letter) is symmetric ([Definition 2](#def-symmetric-relation)): if $a$ has a letter in common with $b$, then $b$ has the same letter in common with $a$.
> - The relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) is not symmetric: rock beats scissors, but scissors does not beat rock.
> - The relation $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent) is not symmetric: Ada is a parent of Ben, but Ben is not a parent of Ada.

> **NOTE:**
>
> **Example 5 (Symmetric and non-symmetric relations on the real numbers)** On $\mathbb{R}$, the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $=$ is [symmetric](#def-symmetric-relation): whenever $a = b$, also $b = a$. The relation $\le$ is not symmetric, since $2 \le 5$ is true but $5 \le 2$ is false.

> **NOTE:**
>
> **Definition 3 (Antisymmetric relation)** Let $R$ be a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$ ([Remark: A relation on a set is a set of pairs](../chapters/relations.llms.md#rem-relation-on-set)). The relation $R$ is **antisymmetric** [\[3\]](#ref-wikipedia_antisymmetric_relation) if, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a, b \in S$, $a \mathrel{R} b$ and $b \mathrel{R} a$ together [imply](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implies) $a = b$.

> **NOTE:**
>
> **Example 6 (Antisymmetric or not)** By its contrapositive ([Definition 1 in Contrapositive and Contradiction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive)), a relation $R$ is antisymmetric ([Definition 3](#def-antisymmetric)) exactly when, for any two different elements $a \ne b$, at most one of $a \mathrel{R} b$ and $b \mathrel{R} a$ holds.
>
> - The relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) is antisymmetric: no two different elements of $G$ beat each other.
> - The relation $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent) is antisymmetric: no two people of $F$ are each other’s parent.
> - The relation $T$ of [Example 1](#exm-shares-letter) is not antisymmetric: $\text{cat} \mathrel{T} \text{cow}$ and $\text{cow} \mathrel{T} \text{cat}$, but cat and cow are different words.
> - For a set $U$, the relation $\subseteq$ ([Definition 1 in Subsets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset)) on the power set $\mathcal{P}(U)$ ([Definition 12 in Subsets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-power-set)) is antisymmetric: if $X \subseteq Y$ and $Y \subseteq X$, then $X = Y$, by [Theorem 2 in Proofs with Sets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#thm-double-inclusion).

# 4 Transitive relations

> **NOTE:**
>
> **Definition 4 (Transitive relation)** Let $\sim$ be a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$. The relation $\sim$ is **transitive** [\[4\]](#ref-wikipedia_transitive_relation) if, for all $a, b, c \in S$, $a \sim b$ and $b \sim c$ together imply $a \sim c$.

> **NOTE:**
>
> **Example 7 (A transitive relation and a relation that is not transitive)**  
>
> - $\le$ is [transitive](#def-transitive): for example, $1 \le 2$ and $2 \le 5$, and indeed $1 \le 5$.
> - $\ne$ is not transitive: $1 \ne 2$ and $2 \ne 1$, but $1 \ne 1$ is false.

> **NOTE:**
>
> **Example 8 (Transitive or not)**  
>
> - The relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) is not transitive ([Definition 4](#def-transitive)), as [Solution 1](#sol-beats-transitive) found.
> - The relation $T$ of [Example 1](#exm-shares-letter) is not transitive: $\text{cat} \mathrel{T} \text{cow}$ and $\text{cow} \mathrel{T} \text{dog}$, but $(\text{cat}, \text{dog}) \notin T$.
> - The relation $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent) is not transitive: Ada is a parent of Ben and Ben is a parent of Dev, but Ada is not a parent of Dev.
> - For a set $U$, the relation $\subseteq$ on $\mathcal{P}(U)$ is transitive, by [Theorem 1 in Proofs with Sets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#thm-subset-transitive).

# 5 Comparing the properties

> **NOTE:**
>
> *Remark 1* (Antisymmetric is not the opposite of symmetric). A relation can be symmetric ([Definition 2](#def-symmetric-relation)) and antisymmetric ([Definition 3](#def-antisymmetric)), only one of the two, or neither:
>
> - the relation ${\mathopen{}\left\{(\text{cow}, \text{cow}), (\text{dog}, \text{dog})\right\}\mathclose{}}$ on $V$ is both, since it relates no word to a different word, so no pair can break either property;
> - the relation $T$ of [Example 1](#exm-shares-letter) is symmetric but not antisymmetric;
> - the relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) is antisymmetric but not symmetric;
> - the relation ${\mathopen{}\left\{(\text{cat}, \text{cow}), (\text{cow}, \text{cat}), (\text{dog}, \text{pig})\right\}\mathclose{}}$ on $V$ is neither: it relates cat and cow both ways, so it is not antisymmetric, and it has $(\text{dog}, \text{pig})$ but not $(\text{pig}, \text{dog})$, so it is not symmetric.
>
> A relation with both properties never relates two different elements: if $a \mathrel{R} b$, then $b \mathrel{R} a$ by symmetry, and then $a = b$ by antisymmetry. So “not symmetric” and “antisymmetric” say different things. A relation is not symmetric when one pair $(a, b)$ in it has its reverse $(b, a)$ missing, while it is antisymmetric when no two different elements are related both ways.

> **NOTE:**
>
> *Remark 2* (Three properties in a matrix and a directed graph). Let $R$ be a relation on a finite set, with matrix $M_R = (m_{ij})$ ([Definition: Matrix of a relation](../chapters/relations.llms.md#def-relation-matrix)) and a directed graph ([Definition: Directed graph of a relation](../chapters/relations.llms.md#def-relation-digraph)).
>
> - $R$ is reflexive ([Definition 1](#def-reflexive)) exactly when every diagonal entry $m_{ii}$ is 1, and exactly when every point of the directed graph has an arrow that comes back to it.
> - $R$ is symmetric ([Definition 2](#def-symmetric-relation)) exactly when $m_{ij} = m_{ji}$ for all $i$ and $j$, and exactly when every arrow from $a$ to $b$ comes with an arrow from $b$ to $a$.
> - $R$ is antisymmetric ([Definition 3](#def-antisymmetric)) exactly when $m_{ij}$ and $m_{ji}$ are never both 1 for $i \ne j$, and exactly when no two different points have arrows both ways between them.
>
> For example, [Figure 1](#fig-shares-letter) has an arrow back to every point, and every arrow there comes with its reverse, so it shows again that $T$ is reflexive and symmetric.

> **NOTE:**
>
> Trefor Bazett defines reflexive, symmetric and transitive relations in [Reflexive, Symmetric, and Transitive Relations on a Set](https://www.youtube.com/watch?v=q0xN_N7l_Kw) (7 min) [\[5\]](#ref-bazettdiscrete).
>
> Trefor Bazett explains why checking these properties means checking every pair in [You need to check EVERY spot for reflexivity, symmetry, and transitivity](https://www.youtube.com/watch?v=TctNssYMXJE) (4 min) [\[5\]](#ref-bazettdiscrete).

# 6 Partial orders

> **NOTE:**
>
> **Definition 5 (Partial order)** Let $R$ be a relation on a set $S$ ([Remark: A relation on a set is a set of pairs](../chapters/relations.llms.md#rem-relation-on-set)). The relation $R$ is a **partial order** on $S$ if it is [reflexive](#def-reflexive), [antisymmetric](#def-antisymmetric), and [transitive](#def-transitive) [\[6\]](#ref-wiktionary_partial_order).

> **NOTE:**
>
> MIT’s 6.042J turns to relations and partial orders, with scheduling as the application in [Lecture 11: Relations, Partial Orders, and Scheduling](https://www.youtube.com/watch?v=1nScXLQAQ9A) (64 min) [\[7\]](#ref-leighton2010mcs).

> **NOTE:**
>
> **Example 9 (Partial orders and relations that are not partial orders)**  
>
> - The [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $\le$ on $\mathbb{R}$ is a [partial order](#def-partial-order). It is [reflexive](#def-reflexive) by [Example 3](#exm-reflexive) and [transitive](#def-transitive) by [Example 7](#exm-transitive). It is [antisymmetric](#def-antisymmetric), since $a \le b$ and $b \le a$ together give $a = b$.
> - For a set $U$, the relation $\subseteq$ ([Definition 1 in Subsets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset)) on the power set ${\mathcal{P}\mathopen{}\left(U\right)\mathclose{}}$ ([Definition 12 in Subsets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-power-set)) is a partial order. It is reflexive by [Theorem 3 in Subsets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/subsets.html#thm-subset-reflexive), transitive by [Theorem 1 in Proofs with Sets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#thm-subset-transitive), and antisymmetric by [Example 6](#exm-antisymmetric-or-not).
> - The relation “divides” ([Definition 2 in Divisibility (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides)) on ${\mathbb{Z}_{> 0}}$ is a partial order. Every positive integer $a$ divides itself, since $a = 1 \cdot a$. If $a \mid b$ for positive integers $a$ and $b$, then $b = k a$ for some positive integer $k$, so $a \le k a = b$. So if $a \mid b$ and $b \mid a$, then $a \le b$ and $b \le a$, which give $a = b$. If $a \mid b$ and $b \mid c$, let $j$ and $k$ be integers with $b = j a$ and $c = k b$. Then $c = (k j) a$, so $a \mid c$.
> - The relation $<$ on $\mathbb{R}$ is not a partial order, since it is not reflexive ([Example 3](#exm-reflexive)).
> - The relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) is not a partial order, since it is not reflexive ([Example 2](#exm-reflexive-or-not)).

> **NOTE:**
>
> **Definition 6 (Total order)** Let $R$ be a [partial order](#def-partial-order) on a set $S$. The partial order $R$ is a **total order** on $S$ if every two elements $a$ and $b$ of $S$ satisfy ${a} \mathrel{R} {b}$ or ${b} \mathrel{R} {a}$ [\[8\]](#ref-wiktionary_total_order).

> **NOTE:**
>
> **Example 10 (Total orders and partial orders that are not total orders)**  
>
> - The [partial order](#def-partial-order) $\le$ on $\mathbb{R}$ is a [total order](#def-total-order), since every two real numbers $a$ and $b$ satisfy $a \le b$ or $b \le a$.
> - The partial order “divides” on ${\mathbb{Z}_{> 0}}$ is not a total order: $2$ does not divide $3$, and $3$ does not divide $2$.
> - For $U = {\mathopen{}\left\{1, 2\right\}\mathclose{}}$, the partial order $\subseteq$ on ${\mathcal{P}\mathopen{}\left(U\right)\mathclose{}}$ is not a total order: neither of ${\mathopen{}\left\{1\right\}\mathclose{}} \subseteq {\mathopen{}\left\{2\right\}\mathclose{}}$ and ${\mathopen{}\left\{2\right\}\mathclose{}} \subseteq {\mathopen{}\left\{1\right\}\mathclose{}}$ holds.

> **NOTE:**
>
> **Exercise 2 (Comparing powers of 2 by “divides”)** By [Example 9](#exm-partial-orders), “[divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides)” is a [partial order](#def-partial-order) on ${\mathbb{Z}_{> 0}}$, so it is one on the smaller set ${\mathopen{}\left\{1, 2, 4, 8\right\}\mathclose{}}$ too.
>
> Is it a [total order](#def-total-order) on ${\mathopen{}\left\{1, 2, 4, 8\right\}\mathclose{}}$?

> **NOTE:**
>
> *Solution 2*. Yes, it is a [total order](#def-total-order). Each number after the first is 2 times the one before it, so $1 \mid 2$, $2 \mid 4$, and $4 \mid 8$. “Divides” is [transitive](#def-transitive), so every number in the list divides all of the later ones. Each number also divides itself. So of any two of these numbers, one divides the other.
>
> On all of ${\mathbb{Z}_{> 0}}$ it is not a total order, because of pairs such as 2 and 3 ([Example 10](#exm-total-orders)).

> **NOTE:**
>
> **Definition 7 (Hasse diagram)**  
>
> Let $R$ be a [partial order](#def-partial-order) on a [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) $S$. For distinct [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) $a$ and $b$ of $S$ with ${a} \mathrel{R} {b}$, say that $a$ is below $b$. The **Hasse diagram** of $R$ is a diagram that draws each element of $S$ as a point, with each element higher on the page than every element below it [\[9\]](#ref-wiktionary_hasse_diagram). It draws a line from $a$ up to $b$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $a$ is below $b$ and no element $c$ of $S$ has $a$ below $c$ and $c$ below $b$.

> **NOTE:**
>
> **Example 11 (The divisors of 12)** [Figure 2](#fig-divisors-twelve-hasse) is the [Hasse diagram](#def-hasse-diagram) of the [partial order](#def-partial-order) “divides” ([Example 9](#exm-partial-orders)) on the set ${\mathopen{}\left\{1, 2, 3, 4, 6, 12\right\}\mathclose{}}$ of divisors of $12$. There is a line from $2$ up to $4$, since $2 \mid 4$ and no other divisor lies between them. There is no line from $2$ up to $12$, since $2 \mid 4$ and $4 \mid 12$. The diagram still shows $2 \mid 12$, as the line from $2$ up to $4$ followed by the line from $4$ up to $12$.
>
> [![Hasse diagram of divisibility on the divisors of 12, with 1 at the bottom and lines going up from 1 to 2 and to 3, from 2 to 4 and to 6, from 3 to 6, and from 4 and 6 up to 12 at the top](../images/relations-divisors-twelve.svg)](../images/relations-divisors-twelve.svg "Figure 2: The Hasse diagram of “divides” on the divisors of 12.")
>
> Figure 2: The [Hasse diagram](#def-hasse-diagram) of “divides” on the divisors of $12$.

# 7 Relations in Racket

> **NOTE:**
>
> **Exercise 3 (Looking up a pair)** In Racket, the relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) can be stored as a list of two-element lists:
>
> ``` racket
> (define beats
>   (list (list 'rock 'scissors)
>         (list 'scissors 'paper)
>         (list 'paper 'rock)))
> ```
>
> `(member x L)` returns `#f` when `x` is not an element of the list `L`. Does `(member (list 'rock 'paper) beats)` return `#f`?

> **NOTE:**
>
> *Solution 3*. Yes. The list `(list 'rock 'paper)` is not an element of `beats`, since rock does not beat paper ([Solution 1](#sol-beats-transitive)), so `member` returns `#f`. When `x` is an element of `L`, `member` returns the part of `L` that starts at `x`, which is not `#f`, as the second of these two calls shows:
>
> ``` racket
> (member (list 'rock 'paper) beats)
> ; #f
> (member (list 'paper 'rock) beats)
> ; '((paper rock))
> ```

> **NOTE:**
>
> **Example 12 (Checking properties in Racket)** The predicate `related?` turns the answer of `member` into `#t` or `#f`:
>
> ``` racket
> (define (related? R a b)
>   (if (member (list a b) R) #t #f))
> ```
>
> `(for/and ([x L]) body)`, with a `body` that returns `#t` or `#f`, evaluates `body` for the elements `x` of the list `L` in order. It returns `#f` as soon as `body` returns `#f`, and `#t` if `body` never does. `for*/and`, which [Remark 3 in Logical Equivalence and Negation (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html#rem-racket-equivalence) uses to go through the rows of a truth table, does the same for every combination of values of its variables, here every two pairs of a relation:
>
> ``` racket
> (define (reflexive? S R)
>   (for/and ([a S])
>     (related? R a a)))
>
> (define (symmetric? R)
>   (for/and ([p R])
>     (related? R (second p) (first p))))
>
> (define (transitive? R)
>   (for*/and ([p R]
>              [q R])
>     (or (not (equal? (second p) (first q)))
>         (related? R (first p) (second q)))))
> ```
>
> - `reflexive?` checks $a \mathrel{R} a$ for each element $a$ of the set `S` ([Definition 1](#def-reflexive)). It needs `S`, because the list `R` says nothing about an element that is in no pair.
> - `symmetric?` checks, for each pair $(a, b)$ in `R`, that $(b, a)$ is in `R` too ([Definition 2](#def-symmetric-relation)).
> - `transitive?` checks, for every two pairs $(a, b)$ and $(b', c)$ of `R`, the conditional “if $b = b'$, then $a \mathrel{R} c$” ([Definition 4](#def-transitive)), written as an `or` by [Corollary 1 in Logical Equivalence and Negation (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html#cor-conditional-as-or).
>
> All three return `#f` for `beats`, as [Example 2](#exm-reflexive-or-not), [Example 4](#exm-symmetric-or-not) and [Example 8](#exm-transitive-or-not) found:
>
> ``` racket
> (reflexive? (list 'rock 'paper 'scissors) beats)
> ; #f
> (symmetric? beats)
> ; #f
> (transitive? beats)
> ; #f
> ```

# Definitions on this page

- [Definition 1 (Reflexive relation)](#def-reflexive)
- [Definition 2 (Symmetric relation)](#def-symmetric-relation)
- [Definition 3 (Antisymmetric relation)](#def-antisymmetric)
- [Definition 4 (Transitive relation)](#def-transitive)
- [Definition 5 (Partial order)](#def-partial-order)
- [Definition 6 (Total order)](#def-total-order)
- [Definition 7 (Hasse diagram)](#def-hasse-diagram)

# References

\[1\]

Wikipedia contributors, “Reflexive relation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Reflexive_relation>

\[2\]

Wikipedia contributors, “Symmetric relation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Symmetric_relation>

\[3\]

Wikipedia contributors, “Antisymmetric relation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Antisymmetric_relation>

\[4\]

Wikipedia contributors, “Transitive relation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Transitive_relation>

\[5\]

T. Bazett, “Discrete math (full course: Sets, logic, proofs, probability, graph theory, etc).” YouTube playlist. Available: <https://www.youtube.com/playlist?list=PLHXZ9OQGMqxersk8fUxiUMSIx0DBqsKZS>

\[6\]

Wiktionary contributors, “Partial order — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/partial_order>

\[7\]

T. Leighton and M. van Dijk, “6.042J mathematics for computer science, fall 2010: Video lectures.” MIT OpenCourseWare, 2010. Available: <https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/video_galleries/video-lectures/>

\[8\]

Wiktionary contributors, “Total order — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/total_order>

\[9\]

Wiktionary contributors, “Hasse diagram — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/Hasse_diagram>

Back to top
