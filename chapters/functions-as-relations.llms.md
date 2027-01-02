# Functions as Relations

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

A function as a relation with one output for each input, and injective, surjective and bijective functions

Published

Last modified: 2027-01-02 02:19:10 (PST)

> **NOTE:**
>
> These come from Kameron Decker Harris’s Fall 2026 lecture notes on relations:
>
> - a function from $A$ to $B$ as a relation that relates each element of $A$ to exactly one element of $B$;
> - the domain, codomain and range of a function;
> - injective, surjective and bijective functions.
>
> The exercises, the other examples, the Racket functions and the proofs are new.
>
> The idea of giving a proof outline for each of [injective](#def-injective), [surjective](#def-surjective), and [bijective](#def-bijective) comes from Stanford CS 103’s [Guide to Proofs on Discrete Structures](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/guide_to_proofs_on_discrete_structures). The wording of our outlines and their examples are new.

# 1 Telling functions from other relations

> **NOTE:**
>
> **Exercise 1 (How many does each one beat?)** In the relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats), how many elements of $G$ does each element of $G$ beat?

> **NOTE:**
>
> *Solution 1*. Exactly one each: rock beats only scissors, paper beats only rock, and scissors beats only paper. So “the element that $a$ beats” names one element of $G$ for each $a \in G$, which is what a function ([Definition 1 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)) from $G$ to $G$ does.

> **NOTE:**
>
> **Example 1 (The graph of a length function)** Let the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\operatorname{len}_K : K \to {\mathbb{Z}_{\geq 0}}$ give the length of each word of the set $K$ of [Exercise: Words of the same length](../chapters/equivalence-relations.llms.md#exr-same-length), so $\operatorname{len}_K(a) = {\operatorname{len}\mathopen{}\left(a\right)\mathclose{}}$ for each word $a$, as in [Example: Having the same length is an equivalence relation](../chapters/equivalence-relations.llms.md#exm-same-length). For example, $\operatorname{len}_K(\text{let}) = 3$. Its [domain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-domain) is $K$, and its [codomain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-codomain) is the set of [non-negative integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers). Its [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) is the set of six [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair)
>
> $${\mathopen{}\left\{(\text{if}, 2), (\text{let}, 3), (\text{cond}, 4), (\text{list}, 4), (\text{cons}, 4), (\text{define}, 6)\right\}\mathclose{}}.
> \tag{1}$$
>
> This set is a [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of $K \times {\mathbb{Z}_{\geq 0}}$, so it is [a relation from](../chapters/relations.llms.md#def-binary-relation) $K$ to ${\mathbb{Z}_{\geq 0}}$. Each word is the first entry of exactly one pair.

> **NOTE:**
>
> **Example 2 (Drawing the graph of the length function)** [Figure 1](#fig-graph-length) draws the [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) of $\operatorname{len}_K$ from [Example 1](#exm-graph-length) as six points, with the word across and its length up. Each word has exactly one point above it, which is what makes the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) the graph of a function.
>
> [![A plot with the six words if, let, cond, list, cons, and define along the horizontal axis and length from 0 to 7 up the vertical axis. There is one dot above each word, labeled with its pair: (if, 2), (let, 3), (cond, 4), (list, 4), (cons, 4), and (define, 6). The dots for cond, list, and cons are at the same height.](../images/functions-graph-length.svg)](../images/functions-graph-length.svg "Figure 1: The graph of \operatorname{len}_K, one point for each of its six pairs.")
>
> Figure 1: The [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) of $\operatorname{len}_K$, one point for each of its six pairs.

> **NOTE:**
>
> *Remark 1* (Two uses of the word “graph”). The graph of a function ([Definition 11 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph)) is a set of ordered pairs: the relation that the function gives. The directed graph of a relation ([Definition: Directed graph of a relation](../chapters/relations.llms.md#def-relation-digraph)) is a drawing of a relation on a set, with points and arrows. The two share a word but are different things. For a function from a set to itself, the directed graph of its graph draws one arrow from each point.

> **NOTE:**
>
> **Theorem 1 (Functions are relations with one output per input)** Let $A$ and $B$ be sets, and let $R$ be a relation from $A$ to $B$ ([Definition: Relation from one set to another](../chapters/relations.llms.md#def-binary-relation)). Then $R$ is the graph ([Definition 11 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph)) of a function $f : A \to B$ ([Definition 1 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)) if and only if each $a \in A$ is related by $R$ to exactly one $b \in B$. That function is then the only one whose graph is $R$.

> **NOTE:**
>
> *Proof*. ($\Rightarrow$) Suppose $R = {\mathopen{}\left\{(a, f(a)) : a \in A\right\}\mathclose{}}$ for a function $f : A \to B$, and let $a \in A$. Then $a \mathrel{R} f(a)$. If also $a \mathrel{R} b$, then $(a, b) = (a', f(a'))$ for some $a' \in A$, so $a' = a$ and $b = f(a)$ ([Definition 1 in Cartesian Products (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair)). So $f(a)$ is the only element of $B$ related to $a$.
>
> ($\Leftarrow$) Suppose each $a \in A$ is related to exactly one element of $B$, and let $f(a)$ be that element. Then $f$ assigns exactly one element of $B$ to each $a \in A$, so it is a function $f : A \to B$. Its graph is $R$, since $(a, b) \in R$ exactly when $b$ is the element related to $a$, which is $f(a)$.
>
> Two functions $f, g : A \to B$ with the same graph $R$ have $f(a) = g(a)$ for every $a \in A$, since each is the one element related to $a$ by $R$. So they are the same function.

> **NOTE:**
>
> Trefor Bazett defines a function as a relation in [Formal Definition of a Function using the Cartesian Product](https://www.youtube.com/watch?v=-a5FaFp87N4) (6 min) [\[1\]](#ref-bazettdiscrete).
>
> Trefor Bazett checks whether a relation is a function in [Example: Is this relation a function?](https://www.youtube.com/watch?v=b_sxTCjruJE) (5 min) [\[1\]](#ref-bazettdiscrete).

> **NOTE:**
>
> **Example 3 (A relation that is the graph of a function)** The [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) relates each [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of $G$ to exactly one element, as [Solution 1](#sol-beats-one) found. So $B$ is [the graph of a function](#thm-function-relation) $b : G \to G$:
>
> - $b(\text{rock}) = \text{scissors}$;
> - $b(\text{scissors}) = \text{paper}$;
> - $b(\text{paper}) = \text{rock}$.

> **NOTE:**
>
> **Example 4 (Two relations that are not functions)**  
>
> - The [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $H$ of [Example: Words and their letters](../chapters/relations.llms.md#exm-word-letters) is not the [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) of a function from $W$ to $L$, since cat is related to two letters, c and t.
> - The relation $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent) is not the graph of a function from $F$ to $F$, for two reasons: Ada is related to two people, and Dev is related to none.

> **NOTE:**
>
> **Example 5 (Drawing a function and a relation that is not a function)** [Figure 2](#fig-function-or-not) draws the [relations](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $B$ of [Example 3](#exm-function-or-not) and $P$ of [Example 4](#exm-not-function) as [arrow diagrams](../chapters/relations.llms.md#def-arrow-diagram). In [Figure 2 (a)](#fig-function-or-not-b), one arrow leaves each element of $G$. In [Figure 2 (b)](#fig-function-or-not-p), two arrows leave Ada, and none leave Dev or Eva.
>
> [![Arrow diagram from G to G, both columns listing rock, paper, and scissors. One arrow leaves each element on the left: rock to scissors, paper to rock, and scissors to paper.](../images/functions-b.svg)](../images/functions-b.svg "Figure 2 (a): The function b, from “beats”.")
>
> \(a\) The function $b$, from “beats”.
>
> [![Arrow diagram from F to F, both columns listing Ada, Ben, Cora, Dev, and Eva. Two arrows, in orange, leave Ada: to Ben and to Cora. One arrow leaves Ben, to Dev, and one leaves Cora, to Eva. Dev and Eva, in orange on the left, have no arrows.](../images/functions-parent.svg)](../images/functions-parent.svg "Figure 2 (b): The relation P, “is a parent of”.")
>
> \(b\) The relation $P$, “is a parent of”.
>
> Figure 2: A function, and a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) that is not one, with the failures in orange.

> **NOTE:**
>
> **Example 6 (Counting the outputs of an input in Racket)** Store a finite [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) as a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair), as in [Exercise: Looking up a pair](../chapters/relation-properties.llms.md#exr-racket-member). `(for/sum ([x L]) body)` evaluates `body` once for each element `x` of the list `L`, and returns the sum of the values. So `count-outputs` counts the pairs of `R` whose first entry is `a`, as in this relation of cat to its letters c and t:
>
> Show code
>
> ``` racket
> (define (count-outputs R a)
>   (for/sum ([p R])
>     (if (equal? (first p) a) 1 0)))
>
> (count-outputs (list (list 'cat 'c) (list 'cat 't)) 'cat)
> ; 2
> ```

> **NOTE:**
>
> **Example 7 (Counting the outputs of “beats” in Racket)** Store [the relation “beats”](../chapters/relations.llms.md#exm-beats) as a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair):
>
> Show code
>
> ``` racket
> (define beats
>   (list (list 'rock 'scissors)
>         (list 'scissors 'paper)
>         (list 'paper 'rock)))
> ```
>
> [`count-outputs`](#exm-racket-count-outputs) counts one output for each [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of $G = {\mathopen{}\left\{\text{rock}, \text{paper}, \text{scissors}\right\}\mathclose{}}$:
>
> Show code
>
> ``` racket
> (list (count-outputs beats 'rock)
>       (count-outputs beats 'paper)
>       (count-outputs beats 'scissors))
> ; '(1 1 1)
> ```

> **NOTE:**
>
> **Example 8 (Checking for one output per input in Racket)** With [`count-outputs`](#exm-racket-count-outputs) and [`for/and`](../chapters/relation-properties.llms.md#rem-racket-for-and), `function?` checks [the condition for a relation `R` to be the graph of a function](#thm-function-relation): each [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `A` has exactly one output.
>
> Show code
>
> ``` racket
> (define (function? A R)
>   (for/and ([a A])
>     (= (count-outputs R a) 1)))
> ```
>
> It returns `#t` for [the list `beats`](#exm-racket-beats-counts), as [Example 3](#exm-function-or-not) found:
>
> Show code
>
> ``` racket
> (function? (list 'rock 'paper 'scissors) beats)
> ; #t
> ```

# 2 The image of a function

> **NOTE:**
>
> **Example 9 (The images of two functions)**  
>
> - [The function](#exm-graph-length) $\operatorname{len}_K : K \to {\mathbb{Z}_{\geq 0}}$ has the [image](https://morrison-lab.github.io/mcs/chapters/functions.html#def-image-of-subset) $\operatorname{len}_K(K) = {\mathopen{}\left\{2, 3, 4, 6\right\}\mathclose{}}$, the lengths that occur. Most non-negative integers, such as 1 and 5, are in its [codomain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-codomain) ${\mathbb{Z}_{\geq 0}}$ but not in its image.
> - The function $b : G \to G$ of [Example 3](#exm-function-or-not) has [domain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-domain) and codomain $G$, and its image is all of $G$, since each element of $G$ is beaten by some element.

> **NOTE:**
>
> **Exercise 2 (Writing a string twice)** Let ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ be the set of strings over the alphabet ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ ([Definition 4 in Recursion (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), [Definition 3 in Recursion (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-alphabet)), and let $\operatorname{dup}: {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ write a string twice: ${\operatorname{dup}\mathopen{}\left(s\right)\mathclose{}} = s s$, the string $s$ followed by $s$. For example, ${\operatorname{dup}\mathopen{}\left(01\right)\mathclose{}} = 0101$.
>
> Is there a string $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ with ${\operatorname{dup}\mathopen{}\left(s\right)\mathclose{}} = 010$?

> **NOTE:**
>
> *Solution 2*. No. If $s$ has $n$ symbols, then ${\operatorname{dup}\mathopen{}\left(s\right)\mathclose{}} = s s$ has $2n$ symbols, an even number. The string $010$ has 3 symbols, an odd number, so it is not ${\operatorname{dup}\mathopen{}\left(s\right)\mathclose{}}$ for any $s$. So $010$ is in the codomain ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ of $\operatorname{dup}$ but not in its [image](https://morrison-lab.github.io/mcs/chapters/functions.html#def-image-of-subset).

# 3 Injective functions

> **NOTE:**
>
> **Definition 1 (Injective function (one-to-one function))** A function $f : A \to B$ ([Definition 1 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)) is **injective** [\[2\]](#ref-wikipedia_injective_function) (also called **one-to-one**) if, for all $a, a' \in A$, $f(a) = f(a')$ implies $a = a'$.

> **NOTE:**
>
> Luvreet Sangha proves that a function is injective in [2.3.3 Proving a Function is Injective](https://www.youtube.com/watch?v=Y1Xzyo0KMMM) (10 min) [\[3\]](#ref-sangha2024discrete).

> **NOTE:**
>
> *Remark 2* (Proving that a function is injective). To prove that a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : A \to B$ is [injective](#def-injective), show that the implication in the definition holds for every pair of inputs:
>
> 1.  Let $a$ and $a'$ be arbitrary elements of $A$, and assume $f(a) = f(a')$.
> 2.  Use the rule for $f$ to turn that equation into $a = a'$.
>
> The proof may choose no particular values for $a$ and $a'$, because the definition makes a claim about all pairs. Proving the [contrapositive](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive) also works: assume $a \ne a'$ and show $f(a) \ne f(a')$.

> **NOTE:**
>
> *Remark 3* (Disproving that a function is injective). To prove that a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : A \to B$ is not [injective](#def-injective), one [counterexample](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-counterexample) is enough: name two specific inputs $a \ne a'$ and show that $f(a) = f(a')$.
>
> Showing that each input has only one output proves nothing here, since every function has that property. Injectivity is the converse claim, that each output comes from only one input.

> **NOTE:**
>
> **Example 10 (An injective proof and a counterexample)** Let $f : \mathbb{Z}\to \mathbb{Z}$ be the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with $f(n) = 2n + 3$, and let $g : \mathbb{Z}\to \mathbb{Z}$ be the function with $g(n) = n^2$.
>
> $f$ is [injective](#def-injective). Let $m, n \in \mathbb{Z}$, and assume $f(m) = f(n)$. Then $2m + 3 = 2n + 3$. Subtracting 3 from both sides gives $2m = 2n$, and dividing both sides by 2 gives $m = n$.
>
> $g$ is not injective. The inputs $2$ and $-2$ are different, and $g(2) = 4 = g(-2)$.

> **NOTE:**
>
> **Example 11 (Doubling a string is injective)** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\operatorname{dup}$ of [Exercise 2](#exr-dup-odd) is [injective](#def-injective).
>
> Suppose ${\operatorname{dup}\mathopen{}\left(s\right)\mathclose{}} = {\operatorname{dup}\mathopen{}\left(t\right)\mathclose{}}$, so $s s = t t$. The [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $s s$ and $t t$ have the same length, so $s$ and $t$ have the same length $n$. The first $n$ symbols of $s s$ are $s$, and the first $n$ symbols of $t t$ are $t$. So $s = t$.

> **NOTE:**
>
> **Example 12 (Two length functions that are not injective)** By the [contrapositive](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive) of its definition, a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is [injective](#def-injective) [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) different inputs always give different outputs.
>
> - The function $\operatorname{len}_K$ of [Example 1](#exm-graph-length) is not injective, since $\operatorname{len}_K(\text{cond})$ and $\operatorname{len}_K(\text{list})$ are both 4, but $\text{cond} \ne \text{list}$.
> - Let $\operatorname{len}: {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to {\mathbb{Z}_{\geq 0}}$ give the length of a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), its number of symbols, as for [the length of a list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list-length). This function is not injective, since ${\operatorname{len}\mathopen{}\left(01\right)\mathclose{}}$ and ${\operatorname{len}\mathopen{}\left(10\right)\mathclose{}}$ are both 2, but $01 \ne 10$.

> **NOTE:**
>
> **Example 13 (Drawing an injective function and a function that is not injective)** [Figure 3](#fig-injective) draws $\operatorname{dup}$ of [Example 11](#exm-double-injective) on four [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) and $\operatorname{len}_K$ of [Example 12](#exm-injective-or-not) as [arrow diagrams](../chapters/relations.llms.md#def-arrow-diagram). In [Figure 3 (a)](#fig-injective-dup), no two arrows end at the same output. In [Figure 3 (b)](#fig-injective-len), three arrows end at 4.
>
> [![Arrow diagram from four inputs, 0, 1, 01, and 10, to four outputs, 00, 11, 0101, and 1010. Each input has one arrow, straight across, and each output receives one arrow.](../images/functions-dup.svg)](../images/functions-dup.svg "Figure 3 (a): \operatorname{dup} on four strings.")
>
> \(a\) $\operatorname{dup}$ on four strings.
>
> [![Arrow diagram from the six words of K to the non-negative integers 0 through 6 followed by dots. if goes to 2, let to 3, and define to 6. cond, list, and cons all go to 4, and those three arrows and the 4 are in orange.](../images/functions-len-collision.svg)](../images/functions-len-collision.svg "Figure 3 (b): \operatorname{len}_K.")
>
> \(b\) $\operatorname{len}_K$.
>
> Figure 3: An [injective function](#def-injective) and a function that is not, with the collision in orange.

# 4 Surjective functions

> **NOTE:**
>
> **Definition 2 (Surjective function (onto function))** A function $f : A \to B$ ([Definition 1 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)) is **surjective** [\[4\]](#ref-wikipedia_surjective_function) (also called **onto**) if, for every $b \in B$, there is some $a \in A$ with $f(a) = b$.

> **NOTE:**
>
> Luvreet Sangha defines injective and surjective functions in [2.3.2 What are Injective and Surjective Functions?](https://www.youtube.com/watch?v=XbAbY6qmu_A) (11 min) [\[3\]](#ref-sangha2024discrete).
>
> Luvreet Sangha proves that a function is surjective in [2.3.4 Proving a Function is Surjective](https://www.youtube.com/watch?v=wXdybore88E) (8 min) [\[3\]](#ref-sangha2024discrete).

> **NOTE:**
>
> *Remark 4* (Proving that a function is surjective). To prove that a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : A \to B$ is [surjective](#def-surjective), start from an element of the [codomain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-codomain):
>
> 1.  Let $b$ be an arbitrary element of $B$.
> 2.  Name an input $a$, usually by solving $f(a) = b$ for $a$ on scratch paper.
> 3.  Check that this $a$ is in $A$.
> 4.  Compute $f(a)$ and show that it equals $b$.
>
> Do not skip step 3, since solving can give a value outside $A$, such as a fraction when $A$ is a set of integers.

> **NOTE:**
>
> *Remark 5* (Disproving that a function is surjective). To prove that a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : A \to B$ is not [surjective](#def-surjective), name one specific $b \in B$ and show that no $a \in A$ has $f(a) = b$. That second part is a claim about every input, so it needs a general argument. Trying a few values proves nothing.

> **NOTE:**
>
> **Example 14 (A surjective proof and a missed value)** Let $f : \mathbb{Z}\to \mathbb{Z}$ be the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with $f(n) = n + 5$, and let $h : \mathbb{Z}\to \mathbb{Z}$ be the function with $h(n) = 2n$.
>
> $f$ is [surjective](#def-surjective). Let $b \in \mathbb{Z}$, and let $a = b - 5$. The difference of two integers is an integer, so $a \in \mathbb{Z}$. Then $f(a) = (b - 5) + 5 = b$.
>
> $h$ is not surjective. The integer $1$ is not a value of $h$. For every $n \in \mathbb{Z}$, $h(n) = 2n$ is even, and $1$ is odd. Solving $2n = 1$ gives $n = 1/2$, which is not in $\mathbb{Z}$.

> **NOTE:**
>
> **Example 15 (Surjective or not)**  
>
> - The function $\operatorname{len}: {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to {\mathbb{Z}_{\geq 0}}$ of [Example 12](#exm-injective-or-not) is [surjective](#def-surjective): for each $n \ge 0$, the string of $n$ zeros has length $n$.
> - The function $\operatorname{dup}$ of [Exercise 2](#exr-dup-odd) is not surjective, since $010$ is not in its [image](https://morrison-lab.github.io/mcs/chapters/functions.html#def-image-of-subset) ([Solution 2](#sol-dup-odd)).
> - The function $\operatorname{len}_K$ of [Example 1](#exm-graph-length) is not surjective, since no word of $K$ has length 5.

> **NOTE:**
>
> **Example 16 (Drawing two functions, one surjective)** [Figure 4](#fig-surjective) draws $b$ from [Example 3](#exm-function-or-not) and $\operatorname{len}_K$ from [Example 15](#exm-surjective-or-not) as [arrow diagrams](../chapters/relations.llms.md#def-arrow-diagram). In [Figure 4 (a)](#fig-surjective-b), every element of $G$ on the right receives an arrow, so $b$ is [surjective](#def-surjective). In [Figure 4 (b)](#fig-surjective-len), no arrow reaches 0, 1, or 5.
>
> [![Arrow diagram from G to G, both columns listing rock, paper, and scissors. rock goes to scissors, paper to rock, and scissors to paper, so each element on the right receives one arrow.](../images/functions-b.svg)](../images/functions-b.svg "Figure 4 (a): The function b.")
>
> \(a\) The function $b$.
>
> [![Arrow diagram from the six words of K to the non-negative integers 0 through 6 followed by dots. if goes to 2, let to 3, cond, list, and cons to 4, and define to 6. The numbers 0, 1, and 5 are in gray italics and receive no arrow.](../images/functions-len-missed.svg)](../images/functions-len-missed.svg "Figure 4 (b): \operatorname{len}_K.")
>
> \(b\) $\operatorname{len}_K$.
>
> Figure 4: A [surjective function](#def-surjective) and one that is not, with missed outputs in gray italics.

# 5 Bijective functions

> **NOTE:**
>
> **Definition 3 (Bijective function (bijection))** A function $f : A \to B$ ([Definition 1 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)) is **bijective** [\[5\]](#ref-wikipedia_bijection) (also called a **bijection**) if it is injective ([Definition 1](#def-injective)) and surjective ([Definition 2](#def-surjective)).

> **NOTE:**
>
> *Remark 6* (Proving or disproving that a function is bijective). A proof that a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is [bijective](#def-bijective) has two parts, each with its own label:
>
> 1.  a proof that it is [injective](#def-injective), following [Remark 2](#rem-injective-proof);
> 2.  a proof that it is [surjective](#def-surjective), following [Remark 4](#rem-surjective-proof).
>
> To prove that a function is not bijective, show that one of the two properties fails:
>
> - to show that it is not injective, follow [Remark 3](#rem-injective-disproof);
> - to show that it is not surjective, follow [Remark 5](#rem-surjective-disproof).
>
> [Example 10](#exm-injective-proof) and [Example 14](#exm-surjective-proof) work through each half.

> **NOTE:**
>
> Luvreet Sangha defines a bijection in [2.3.5 What is a Bijection?](https://www.youtube.com/watch?v=_qdYjdyyLDM) (6 min) [\[3\]](#ref-sangha2024discrete).

> **NOTE:**
>
> **Example 17 (Flipping a string is bijective)** Let $\operatorname{flip}: {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ change every 0 of a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) to 1 and every 1 to 0, so that ${\operatorname{flip}\mathopen{}\left(0010\right)\mathclose{}} = 1101$. Flipping twice changes each symbol back:
>
> $${\operatorname{flip}\mathopen{}\left({\operatorname{flip}\mathopen{}\left(s\right)\mathclose{}}\right)\mathclose{}} = s
> \quad\text{for every } s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*.
> \tag{2}$$
>
> If ${\operatorname{flip}\mathopen{}\left(s\right)\mathclose{}} = {\operatorname{flip}\mathopen{}\left(t\right)\mathclose{}}$, then flipping both sides gives $s = t$, so $\operatorname{flip}$ is [injective](#def-injective). Each $s$ is $\operatorname{flip}$ of the string ${\operatorname{flip}\mathopen{}\left(s\right)\mathclose{}}$, so $\operatorname{flip}$ is [surjective](#def-surjective). It is both, so it is [bijective](#def-bijective).

> **NOTE:**
>
> **Example 18 (Beating is bijective)** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $b : G \to G$ of [Example 3](#exm-function-or-not) is [bijective](#def-bijective): its three values are the three different elements of $G$.

> **NOTE:**
>
> **Example 19 (Drawing two bijective functions)** [Figure 5](#fig-bijective) draws the [bijective functions](#def-bijective) $\operatorname{flip}$ of [Example 17](#exm-bijective-or-not) and $b$ of [Example 18](#exm-bijective-game). In both diagrams, every output receives exactly one arrow, so each output is paired with exactly one input. [Figure 3 (b)](#fig-injective-len) and [Figure 4 (b)](#fig-surjective-len) show the two ways $\operatorname{len}_K$ fails.
>
> [![Arrow diagram from the four strings 00, 01, 10, and 11 to the same four strings. 00 goes to 11, 01 to 10, 10 to 01, and 11 to 00, so each output receives one arrow.](../images/functions-flip.svg)](../images/functions-flip.svg "Figure 5 (a): \operatorname{flip} on the strings of length 2.")
>
> \(a\) $\operatorname{flip}$ on the strings of length 2.
>
> [![Arrow diagram from G to G, both columns listing rock, paper, and scissors. rock goes to scissors, paper to rock, and scissors to paper, so each output receives one arrow.](../images/functions-b.svg)](../images/functions-b.svg "Figure 5 (b): The function b.")
>
> \(b\) The function $b$.
>
> Figure 5: Two [bijective functions](#def-bijective).

> **NOTE:**
>
> **Example 20 (Three functions that are not bijective)**  
>
> - The function $\operatorname{len}$ of [Example 12](#exm-injective-or-not) is not [injective](#def-injective), since ${\operatorname{len}\mathopen{}\left(01\right)\mathclose{}} = {\operatorname{len}\mathopen{}\left(10\right)\mathclose{}}$, so it is not [bijective](#def-bijective).
> - The function $\operatorname{len}_K$ of [Example 1](#exm-graph-length) is not injective, since $\operatorname{len}_K(\text{cond}) = \operatorname{len}_K(\text{list})$, so it is not bijective.
> - The function $\operatorname{dup}$ of [Exercise 2](#exr-dup-odd) is not [surjective](#def-surjective), since $010$ is not in its [image](https://morrison-lab.github.io/mcs/chapters/functions.html#def-image-of-subset), so it is not bijective.

# Definitions on this page

- [Definition 1 (Injective function (one-to-one function))](#def-injective)
- [Definition 2 (Surjective function (onto function))](#def-surjective)
- [Definition 3 (Bijective function (bijection))](#def-bijective)

# References

\[1\]

T. Bazett, “Discrete math (full course: Sets, logic, proofs, probability, graph theory, etc).” YouTube playlist. Available: <https://www.youtube.com/playlist?list=PLHXZ9OQGMqxersk8fUxiUMSIx0DBqsKZS>

\[2\]

Wikipedia contributors, “Injective function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Injective_function>

\[3\]

L. Sangha, “Discrete math (full course), math 51, santa clara university.” YouTube playlist, 2024. Available: <https://www.youtube.com/playlist?list=PLShth7hrtLHOsT1pv0cvxP00rq1m6vETw>

\[4\]

Wikipedia contributors, “Surjective function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Surjective_function>

\[5\]

Wikipedia contributors, “Bijection — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Bijection>

Back to top
