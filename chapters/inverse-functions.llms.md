# Inverse Functions and Composition

Code

The identity function, inverse functions, and composing functions

Published

Last modified: 2026-12-31 14:44:07 (PST)

> **NOTE:**
>
> The identity function, and the fact that a function has an inverse function exactly when it is bijective, come from Kameron Decker Harris’s Fall 2026 lecture notes on relations. The exercises, the other examples and the proofs are new.

# 1 The identity function

> **NOTE:**
>
> **Exercise 1 (Flipping twice)** With $\operatorname{flip}$ as in [Example: Flipping a string is bijective](../chapters/functions-as-relations.llms.md#exm-bijective-or-not), what is ${\operatorname{flip}\mathopen{}\left({\operatorname{flip}\mathopen{}\left(0110\right)\mathclose{}}\right)\mathclose{}}$?

> **NOTE:**
>
> *Solution 1*. First ${\operatorname{flip}\mathopen{}\left(0110\right)\mathclose{}} = 1001$, and then ${\operatorname{flip}\mathopen{}\left(1001\right)\mathclose{}} = 0110$. So flipping twice gives back the string we started with, $0110$.

> **NOTE:**
>
> **Definition 1 (Identity function)** The **[identity function](https://en.wiktionary.org/wiki/identity_function)** on a set $A$ [\[1\]](#ref-wikipedia_identity_function) is the function $\operatorname{id}_A : A \to A$ ([Definition 1 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)) with $\operatorname{id}_A(a) = a$ for every $a \in A$.

> **NOTE:**
>
> **Example 1 (Identity functions)**  
>
> - Flipping twice is the [identity function](#def-identity-function) on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$: ${\operatorname{flip}\mathopen{}\left({\operatorname{flip}\mathopen{}\left(s\right)\mathclose{}}\right)\mathclose{}} = s$ for every $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$, as [Solution 1](#sol-flip-twice) found for $s = 0110$.
> - The [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) of the identity function on $G$ is the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $B^3$ of [Example: The higher powers of “beats”](../chapters/relation-composition.llms.md#exm-beats-cube), which relates each [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of $G$ to itself.

> **NOTE:**
>
> **Example 2 (Flipping twice)** [Figure 1](#fig-flip-twice) draws $\operatorname{flip}$ followed by $\operatorname{flip}$ on the four strings of length 2. Following the two arrows from any string on the left leads back to the same string on the right, as the [identity function](#def-identity-function) of [Example 1](#exm-identity-function) does.
>
> [![Three columns, each listing 00, 01, 10, and 11. Arrows go from each string to its flip in the next column: 00 to 11, 01 to 10, 10 to 01, and 11 to 00. So each string on the left reaches the same string on the right.](../images/functions-flip-twice.svg)](../images/functions-flip-twice.svg "Figure 1: \operatorname{flip} followed by \operatorname{flip}.")
>
> Figure 1: $\operatorname{flip}$ followed by $\operatorname{flip}$.

# 2 Inverse functions

> **NOTE:**
>
> **Example 3 (A function that is its own inverse)** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\operatorname{flip}$ of [Example: Flipping a string is bijective](../chapters/functions-as-relations.llms.md#exm-bijective-or-not) is its own [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function), since ${\operatorname{flip}\mathopen{}\left({\operatorname{flip}\mathopen{}\left(s\right)\mathclose{}}\right)\mathclose{}} = s$ for every $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$:
>
> $${\operatorname{flip}^{-1}} = \operatorname{flip}.
> \tag{1}$$

> **NOTE:**
>
> **Example 4 (The element that beats a given one)** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $b : G \to G$ of [Example: A relation that is the graph of a function](../chapters/functions-as-relations.llms.md#exm-function-or-not) has an [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function), which takes each $a \in G$ to the element that beats $a$:
>
> $$\begin{aligned}
> {b^{-1}}(\text{scissors}) &= \text{rock}
> \\ {b^{-1}}(\text{paper}) &= \text{scissors}
> \\ {b^{-1}}(\text{rock}) &= \text{paper}
> \end{aligned}
> \tag{2}$$
>
> Its [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) is the [inverse relation](../chapters/relation-composition.llms.md#def-inverse-relation) ${B^{-1}}$ of [Example: The inverse of “beats”](../chapters/relation-composition.llms.md#exm-inverse-relation).

> **NOTE:**
>
> **Example 5 (Drawing a function and its inverse)** [Figure 2](#fig-inverse-b) draws the function $b$ and its [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) ${b^{-1}}$ of [Example 4](#exm-inverse-game). Each arrow of [Figure 2 (a)](#fig-inverse-b-b) is reversed in [Figure 2 (b)](#fig-inverse-b-inv). Each element of $G$ still has exactly one arrow leaving it. So ${b^{-1}}$ is a function.
>
> [![Arrow diagram from G to G, both columns listing rock, paper, and scissors. rock goes to scissors, paper to rock, and scissors to paper.](../images/functions-b.svg)](../images/functions-b.svg "Figure 2 (a): The function b.")
>
> \(a\) The function $b$.
>
> [![Arrow diagram from G to G, both columns listing rock, paper, and scissors. scissors goes to rock, rock to paper, and paper to scissors.](../images/functions-b-inverse.svg)](../images/functions-b-inverse.svg "Figure 2 (b): Its inverse function {b^{-1}}.")
>
> \(b\) Its inverse function ${b^{-1}}$.
>
> Figure 2: A function and its [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function).

> **NOTE:**
>
> **Exercise 2 (Undoing “the next day”)** Let $D$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of the seven days of the week, and let $t : D \to D$ be the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that sends each day to the next day, so $t(\text{Monday}) = \text{Tuesday}$ and $t(\text{Sunday}) = \text{Monday}$.
>
> What does the [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) of $t$ do to a day?

> **NOTE:**
>
> *Solution 2*. The [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) sends each day to the day before. Going to the next day and then back one day returns to the start, and so does going back one day and then to the next:
>
> $$\begin{aligned}
> {t^{-1}}(t(x)) &= x
> \\ t({t^{-1}}(x)) &= x
> \end{aligned}
> \tag{3}$$
>
> for every $x \in D$. For example, ${t^{-1}}(\text{Monday}) = \text{Sunday}$.

> **NOTE:**
>
> **Example 6 (A function with no inverse function)** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\operatorname{len}_K$ of [Example: The graph of a length function](../chapters/functions-as-relations.llms.md#exm-graph-length) has no [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function). An inverse $g$ would need $g(4)$ to be cond, list, and cons at once.

> **NOTE:**
>
> **Theorem 1 (A function has an inverse function exactly when it is a bijection)** A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : A \to B$ has an [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) if and only if $f$ is [bijective](../chapters/functions-as-relations.llms.md#def-bijective). The [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) of the inverse function is then the [inverse relation](../chapters/relation-composition.llms.md#def-inverse-relation) of the graph of $f$: if $g$ is the inverse function of $f$, then for all $a \in A$ and $b \in B$,
>
> $$(g(b) = a) \iff (f(a) = b).
> \tag{4}$$

> **NOTE:**
>
> *Proof* (A function with an inverse function is a bijection). Let $f : A \to B$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), and suppose $g : B \to A$ is an [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) of $f$.
>
> **Injective.** If $f(a) = f(a')$, then
>
> $$\begin{aligned}
> a
> &= g(f(a))
> && \text{(definition of inverse function)}
> \\
> &= g(f(a'))
> && \text{(} f(a) = f(a') \text{)}
> \\
> &= a'.
> && \text{(definition of inverse function)}
> \end{aligned}
> \tag{5}$$
>
> **Surjective.** Each $b \in B$ has $b = f(g(b))$, so $b$ is the value of $f$ at $g(b) \in A$.

> **NOTE:**
>
> *Proof* (A bijection has an inverse function). Let $f : A \to B$ be a [bijective function](../chapters/functions-as-relations.llms.md#def-bijective), and let $b \in B$. Since $f$ is [surjective](../chapters/functions-as-relations.llms.md#def-surjective), some $a \in A$ has $f(a) = b$. Since $f$ is [injective](../chapters/functions-as-relations.llms.md#def-injective), only one $a$ does. Let $g(b)$ be that $a$. Then $g : B \to A$ is a function with $f(g(b)) = b$ for every $b \in B$.
>
> For $a \in A$, $g(f(a))$ is the one [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) $a'$ with $f(a') = f(a)$, which is $a$ itself. So $g$ is an [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) of $f$.

> **NOTE:**
>
> *Proof* (If $g(b) = a$, then $f(a) = b$). Let $g$ be the [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : A \to B$. Let $a \in A$ and $b \in B$.
>
> If $g(b) = a$, then
>
> $$\begin{aligned}
> f(a)
> &= f(g(b))
> && \text{(} a = g(b) \text{)}
> \\
> &= b.
> && \text{(definition of inverse function)}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> *Proof* (If $f(a) = b$, then $g(b) = a$). Let $g$ be the [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : A \to B$. Let $a \in A$ and $b \in B$. If $f(a) = b$, then
>
> $$\begin{aligned}
> g(b)
> &= g(f(a))
> && \text{(} b = f(a) \text{)}
> \\
> &= a.
> && \text{(definition of inverse function)}
> \end{aligned}
> \tag{7}$$
>
> The two directions together say that $(b, a)$ is in the [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) of $g$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $(a, b)$ is in the graph of $f$.

# 3 Composition

> **NOTE:**
>
> **Theorem 2 (The graph of a composition is a composition of graphs)** Let $g : A \to B$ and $f : B \to C$ be functions ([Definition 1 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)), and write $\Gamma_f$ for the graph ([Definition 11 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph)) of $f$. Then the graph of the composition $f \circ g$ ([Definition 18 in Functions (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition)) is the composition of relations ([Definition: Composition of relations](../chapters/relation-composition.llms.md#def-relation-composition))
>
> $$\Gamma_{f \circ g} = \Gamma_f \circ \Gamma_g.$$

> **NOTE:**
>
> *Proof*. Let $a \in A$ and $c \in C$. By the definition of composition of relations, $(a, c) \in \Gamma_f \circ \Gamma_g$ exactly when some $b \in B$ has $(a, b) \in \Gamma_g$ and $(b, c) \in \Gamma_f$, that is, $b = g(a)$ and $c = f(b)$. Only $b = g(a)$ can work, so this holds exactly when $c = f(g(a)) = (f \circ g)(a)$, which is when $(a, c) \in \Gamma_{f \circ g}$.

> **NOTE:**
>
> **Example 7 (The order of a composition matters)** Let $\operatorname{pad}: {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ put a 0 at the end of a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), so ${\operatorname{pad}\mathopen{}\left(s\right)\mathclose{}} = s 0$ for every string $s$. The two [compositions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition) of $\operatorname{pad}$ with the function $\operatorname{flip}$ of [Example: Flipping a string is bijective](../chapters/functions-as-relations.llms.md#exm-bijective-or-not) send 1 to different strings:
>
> $$\begin{aligned}
> (\operatorname{flip}\circ \operatorname{pad})(1) &= {\operatorname{flip}\mathopen{}\left(10\right)\mathclose{}} = 01
> \\ (\operatorname{pad}\circ \operatorname{flip})(1) &= {\operatorname{pad}\mathopen{}\left(0\right)\mathclose{}} = 00
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> **Example 8 (The order of a composition)** [Figure 3](#fig-function-composition) draws the two compositions of $\operatorname{flip}$ and $\operatorname{pad}$ from [Example 7](#exm-function-composition) on the strings 0 and 1. In [Figure 3 (a)](#fig-flip-after-pad), $\operatorname{pad}$ acts first. [Figure 3 (b)](#fig-pad-after-flip) takes them in the other order. The two compositions send 1 to different strings. The composition $\operatorname{flip}\circ \operatorname{pad}$ sends it to 01. The composition $\operatorname{pad}\circ \operatorname{flip}$ sends it to 00.
>
> [![Three columns: pad sends 0 to 00 and 1 to 10, then flip sends 00 to 11 and 10 to 01.](../images/functions-flip-after-pad.svg)](../images/functions-flip-after-pad.svg "Figure 3 (a): \operatorname{flip}\circ \operatorname{pad}.")
>
> \(a\) $\operatorname{flip}\circ \operatorname{pad}$.
>
> [![Three columns: flip sends 0 to 1 and 1 to 0, then pad sends 1 to 10 and 0 to 00.](../images/functions-pad-after-flip.svg)](../images/functions-pad-after-flip.svg "Figure 3 (b): \operatorname{pad}\circ \operatorname{flip}.")
>
> \(b\) $\operatorname{pad}\circ \operatorname{flip}$.
>
> Figure 3: Two compositions of the same functions.

> **NOTE:**
>
> **Exercise 3 (Padding and then doubling a string)** Take $\operatorname{pad}$ of [Example 7](#exm-function-composition), which puts a $0$ at the end of a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), and $\operatorname{dup}$ of [Exercise: Writing a string twice](../chapters/functions-as-relations.llms.md#exr-dup-odd), which writes a string twice.
>
> Find $(\operatorname{dup}\circ \operatorname{pad})(10)$.

> **NOTE:**
>
> *Solution 3*. In a [composition](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition), the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on the right acts first:
>
> $$\begin{aligned}
> (\operatorname{dup}\circ \operatorname{pad})(10) &= {\operatorname{dup}\mathopen{}\left({\operatorname{pad}\mathopen{}\left(10\right)\mathclose{}}\right)\mathclose{}}
> \\ &= {\operatorname{dup}\mathopen{}\left(100\right)\mathclose{}}
> \\ &= 100100.
> \end{aligned}
> \tag{9}$$
>
> In the other order, the result is ${\operatorname{pad}\mathopen{}\left({\operatorname{dup}\mathopen{}\left(10\right)\mathclose{}}\right)\mathclose{}} = 10100$.

> **NOTE:**
>
> **Example 9 (The length of a string written twice)** Take the length function $\operatorname{len}$ of [Example: Two length functions that are not injective](../chapters/functions-as-relations.llms.md#exm-injective-or-not) and the function $\operatorname{dup}$ of [Exercise: Writing a string twice](../chapters/functions-as-relations.llms.md#exr-dup-odd), which writes a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) twice. For every string $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$,
>
> $$(\operatorname{len}\circ \operatorname{dup})(s) = {\operatorname{len}\mathopen{}\left({\operatorname{dup}\mathopen{}\left(s\right)\mathclose{}}\right)\mathclose{}} = 2 {\operatorname{len}\mathopen{}\left(s\right)\mathclose{}}.
> \tag{10}$$
>
> So the [composition](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition) $\operatorname{len}\circ \operatorname{dup}$ doubles the length of a string.

> **NOTE:**
>
> **Example 10 (Beating the element that beats you)** Let $b$ be the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of [Example: A relation that is the graph of a function](../chapters/functions-as-relations.llms.md#exm-function-or-not), whose [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) is $B$. By [Theorem 2](#thm-composition-graph) and [Example: The square of “beats”](../chapters/relation-composition.llms.md#exm-relation-power), the graph of $b \circ b$ is $B^2 = {B^{-1}}$. By [Theorem 1](#thm-inverse-bijective), ${B^{-1}}$ is also the graph of the [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) ${b^{-1}}$ of [Example 4](#exm-inverse-game). By [Theorem: Functions are relations with one output per input](../chapters/functions-as-relations.llms.md#thm-function-relation), only one function has that graph, so
>
> $$b \circ b = {b^{-1}}.
> \tag{11}$$
>
> So for each $a \in G$, $a$’s victim beats the element that beats $a$.

# Definitions on this page

- [Definition 1 (Identity function)](#def-identity-function)

# References

\[1\]

Wikipedia contributors, “Identity function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Identity_function>

Back to top
