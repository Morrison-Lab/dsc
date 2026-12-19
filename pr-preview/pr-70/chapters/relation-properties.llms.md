# Properties of Relations

Code

Reflexive, symmetric, antisymmetric and transitive relations, and checking them in Racket

Published

Last modified: 2026-12-19 07:11:28 (PST)

> **NOTE:**
>
> Reading reflexivity and symmetry from a matrix or a directed graph comes from Kameron Decker Harris’s Fall 2026 lecture notes on relations. The definition of an antisymmetric relation follows the standard one cited with it. The exercises, the other examples, the Racket functions and the proofs are new.

# 1 Properties of relations

> **NOTE:**
>
> **Exercise 1 (Does rock beat paper?)** In the relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats), rock beats scissors and scissors beats paper. Does rock beat paper?

> **NOTE:**
>
> *Solution 1*. No. The pair $(\text{rock}, \text{paper})$ is not in $B$; paper beats rock, not the other way around. So for $B$, “$a$ beats $b$ and $b$ beats $c$” does not guarantee “$a$ beats $c$”. The properties in this section are rules of this kind, which a relation may or may not follow.

> **NOTE:**
>
> **Example 1 (Words that share a letter)** Let $V = {\mathopen{}\left\{\text{cat}, \text{cow}, \text{dog}, \text{pig}\right\}\mathclose{}}$, and on $V$ let $a \mathrel{T} b$ when the words $a$ and $b$ have at least one letter in common ([Remark: A relation on a set is a set of pairs](../chapters/relations.llms.md#rem-relation-on-set)). For example, $\text{cat} \mathrel{T} \text{cow}$, since both have a c, and $\text{cow} \mathrel{T} \text{dog}$, since both have an o, but $(\text{cat}, \text{dog}) \notin T$. [Figure 1](#fig-shares-letter) is the directed graph ([Definition: Directed graph of a relation](../chapters/relations.llms.md#def-relation-digraph)) of $T$. Each word has a letter in common with itself, so each point has an arrow that comes back to it.
>
> [![A directed graph with points cat, cow, dog and pig in a row, where each point has an arrow back to itself and arrows go both ways between cat and cow, between cow and dog, and between dog and pig.](../images/relations-shares-letter.png)](../images/relations-shares-letter.png "Figure 1: The directed graph of the relation “shares a letter with” on V.")
>
> Figure 1: The directed graph of the relation “shares a letter with” on $V$.

> **NOTE:**
>
> **Definition 1 (Reflexive relation)** Let $\sim$ be a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$. The relation $\sim$ is **reflexive** ([Wikipedia contributors 2026b](#ref-wikipedia_reflexive_relation)) if $a \sim a$ for every $a \in S$.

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

> **NOTE:**
>
> **Definition 2 (Symmetric relation)** Let $\sim$ be a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$. The relation $\sim$ is **symmetric** ([Wikipedia contributors 2026c](#ref-wikipedia_symmetric_relation)) if, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a, b \in S$, $a \sim b$ [implies](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implies) $b \sim a$.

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
> **Definition 3 (Antisymmetric relation)** Let $R$ be a relation on a set $S$ ([Remark: A relation on a set is a set of pairs](../chapters/relations.llms.md#rem-relation-on-set)). The relation $R$ is **antisymmetric** ([Wikipedia contributors 2026a](#ref-wikipedia_antisymmetric_relation)) if, for all $a, b \in S$, $a \mathrel{R} b$ and $b \mathrel{R} a$ together imply $a = b$.

> **NOTE:**
>
> MIT’s 6.042J turns to relations and partial orders, with scheduling as the application in [Lecture 11: Relations, Partial Orders, and Scheduling](https://www.youtube.com/watch?v=1nScXLQAQ9A) (64 min) ([Leighton and van Dijk 2010](#ref-leighton2010mcs)).

> **NOTE:**
>
> **Example 6 (Antisymmetric or not)** By its contrapositive ([Definition 1 in Contrapositive and Contradiction (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive)), a relation $R$ is antisymmetric ([Definition 3](#def-antisymmetric)) exactly when, for any two different elements $a \ne b$, at most one of $a \mathrel{R} b$ and $b \mathrel{R} a$ holds.
>
> - The relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) is antisymmetric: no two different elements of $G$ beat each other.
> - The relation $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent) is antisymmetric: no two people of $F$ are each other’s parent.
> - The relation $T$ of [Example 1](#exm-shares-letter) is not antisymmetric: $\text{cat} \mathrel{T} \text{cow}$ and $\text{cow} \mathrel{T} \text{cat}$, but cat and cow are different words.
> - For a set $U$, the relation $\subseteq$ ([Definition 1 in Subsets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset)) on the power set $\mathcal{P}(U)$ ([Definition 12 in Subsets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-power-set)) is antisymmetric: if $X \subseteq Y$ and $Y \subseteq X$, then $X = Y$, by [Theorem 2 in Proofs with Sets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#thm-double-inclusion).

> **NOTE:**
>
> **Definition 4 (Transitive relation)** Let $\sim$ be a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$. The relation $\sim$ is **transitive** ([Wikipedia contributors 2026d](#ref-wikipedia_transitive_relation)) if, for all $a, b, c \in S$, $a \sim b$ and $b \sim c$ together imply $a \sim c$.

> **NOTE:**
>
> Trefor Bazett defines reflexive, symmetric and transitive relations in [Reflexive, Symmetric, and Transitive Relations on a Set](https://www.youtube.com/watch?v=q0xN_N7l_Kw) (7 min) ([n.d.](#ref-bazettdiscrete)).
>
> Trefor Bazett explains why checking these properties means checking every pair in [You need to check EVERY spot for reflexivity, symmetry, and transitivity](https://www.youtube.com/watch?v=TctNssYMXJE) (4 min) ([n.d.](#ref-bazettdiscrete)).

> **NOTE:**
>
> **Example 7 (A transitive relation and one that is not)**  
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
> - For a set $U$, the relation $\subseteq$ on $\mathcal{P}(U)$ is transitive, by [Theorem 1 in Proofs with Sets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#thm-subset-transitive).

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

# 2 Relations in Racket

> **NOTE:**
>
> **Exercise 2 (Looking up a pair)** In Racket, the relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) can be stored as a list of two-element lists:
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
> *Solution 2*. Yes. The list `(list 'rock 'paper)` is not an element of `beats`, since rock does not beat paper ([Solution 1](#sol-beats-transitive)), so `member` returns `#f`. When `x` is an element of `L`, `member` returns the part of `L` that starts at `x`, which is not `#f`, as the second of these two calls shows:
>
> ``` racket
> (member (list 'rock 'paper) beats)
> ; #f
> (member (list 'paper 'rock) beats)
> ; '((paper rock))
> ```

> **NOTE:**
>
> **Example 9 (Checking properties in Racket)** The predicate `related?` turns the answer of `member` into `#t` or `#f`:
>
> ``` racket
> (define (related? R a b)
>   (if (member (list a b) R) #t #f))
> ```
>
> `(for/and ([x L]) body)` evaluates `body` once for each element `x` of the list `L`, and returns `#f` as soon as `body` returns `#f`, and `#t` if it never does. `for*/and`, which [Remark 3 in Logical Equivalence and Negation (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html#rem-racket-equivalence) uses to go through the rows of a truth table, does the same for every combination of values of its variables, here every two pairs of a relation:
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
> - `transitive?` checks, for every two pairs $(a, b)$ and $(b', c)$ of `R`, the conditional “if $b = b'$, then $a \mathrel{R} c$” ([Definition 4](#def-transitive)), written as an `or` by [Corollary 1 in Logical Equivalence and Negation (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html#cor-conditional-as-or).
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

# References

Bazett, Trefor. n.d. *Discrete Math (Full Course: Sets, Logic, Proofs, Probability, Graph Theory, Etc)*. YouTube playlist. <https://www.youtube.com/playlist?list=PLHXZ9OQGMqxersk8fUxiUMSIx0DBqsKZS>.

Leighton, Tom, and Marten van Dijk. 2010. *6.042J Mathematics for Computer Science, Fall 2010: Video Lectures*. MIT OpenCourseWare. <https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/video_galleries/video-lectures/>.

Wikipedia contributors. 2026a. *Antisymmetric Relation — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Antisymmetric_relation>.

Wikipedia contributors. 2026b. *Reflexive Relation — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Reflexive_relation>.

Wikipedia contributors. 2026c. *Symmetric Relation — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Symmetric_relation>.

Wikipedia contributors. 2026d. *Transitive Relation — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Transitive_relation>.

Back to top
