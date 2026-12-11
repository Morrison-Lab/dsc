# Inverse Functions and Composition

Code

The identity function, inverse functions, and composing functions

Published

Last modified: 2026-12-11 02:46:53 (PST)

> **NOTE:**
>
> The identity function, and the fact that a function has an inverse function exactly when it is bijective, come from Kameron Decker Harris’s Fall 2026 lecture notes on relations. The exercises, the other examples and the proofs are new.

# 1 Inverse functions and composition

> **NOTE:**
>
> **Exercise 1 (Flipping twice)** With $\operatorname{flip}$ as in [Example: Bijective or not](../chapters/functions-as-relations.llms.md#exm-bijective-or-not), what is $\operatorname{flip}(\operatorname{flip}(0110))$?

> **NOTE:**
>
> *Solution 1*. First $\operatorname{flip}(0110) = 1001$, and then $\operatorname{flip}(1001) = 0110$. So flipping twice gives back the string we started with, $0110$.

> **NOTE:**
>
> **Definition 1 (Identity function)** The **[identity function](https://en.wiktionary.org/wiki/identity_function)** on a set $A$ ([Wikipedia contributors 2026](#ref-wikipedia_identity_function)) is the function $\operatorname{id}_A : A \to A$ ([Definition 1 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)) with $\operatorname{id}_A(a) = a$ for every $a \in A$.

> **NOTE:**
>
> **Example 1 (Identity functions)**  
>
> - Flipping twice is the identity function ([Definition 1](#def-identity-function)) on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$: $\operatorname{flip}(\operatorname{flip}(s)) = s$ for every $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$, as [Solution 1](#sol-flip-twice) found for $s = 0110$.
> - The graph ([Definition 10 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph)) of $\operatorname{id}_G$ is the relation $B^3$ of [Example: Powers of “beats”](../chapters/relation-composition.llms.md#exm-relation-power), which relates each element of $G$ to itself.

> **NOTE:**
>
> **Example 2 (Inverse functions of strings and games)**  
>
> - $\operatorname{flip}$ is its own inverse function ([Definition 14 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function)), $\operatorname{flip}^{-1} = \operatorname{flip}$, since $\operatorname{flip}(\operatorname{flip}(s)) = s$ for every $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ ([Example 1](#exm-identity-function)).
> - The function $b : G \to G$ of [Example: Relations that are functions and relations that are not](../chapters/functions-as-relations.llms.md#exm-function-or-not) has the inverse function “the element that beats $a$”, with $b^{-1}(\text{scissors}) = \text{rock}$, $b^{-1}(\text{paper}) = \text{scissors}$ and $b^{-1}(\text{rock}) = \text{paper}$. Its graph is the inverse relation $B^{-1}$ of [Example: Reversing pairs](../chapters/relation-composition.llms.md#exm-inverse-relation).
> - The function $\operatorname{len}_K$ of [Example: The graph of a length function](../chapters/functions-as-relations.llms.md#exm-graph-length) has no inverse function, since an inverse $g$ would need $g(4)$ to be cond, list and cons at once.

> **NOTE:**
>
> **Theorem 1 (A function has an inverse exactly when it is a bijection)** A function $f : A \to B$ ([Definition 1 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)) has an inverse function ([Definition 14 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function)) if and only if $f$ is bijective ([Definition: Bijective function (bijection)](../chapters/functions-as-relations.llms.md#def-bijective)). The graph ([Definition 10 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph)) of the inverse function is then the inverse relation ([Definition: Inverse relation (converse relation)](../chapters/relation-composition.llms.md#def-inverse-relation)) of the graph of $f$.

> **NOTE:**
>
> *Proof*. ($\Rightarrow$) Suppose $g : B \to A$ is an inverse function of $f$.
>
> **Injective.** If $f(a) = f(a')$, then $a = g(f(a)) = g(f(a')) = a'$.
>
> **Surjective.** Each $b \in B$ has $b = f(g(b))$, so $b$ is the value of $f$ at $g(b) \in A$.
>
> ($\Leftarrow$) Suppose $f$ is bijective, and let $b \in B$. Since $f$ is surjective, some $a \in A$ has $f(a) = b$, and since $f$ is injective, only one $a$ does. Let $g(b)$ be that $a$. Then $g : B \to A$ is a function with $f(g(b)) = b$ for every $b \in B$. For $a \in A$, $g(f(a))$ is the one element $a'$ with $f(a') = f(a)$, which is $a$ itself. So $g$ is an inverse function of $f$.
>
> **The graph of the inverse.** In both cases, $f(g(b)) = b$ for every $b \in B$ and $g(f(a)) = a$ for every $a \in A$. Let $a \in A$ and $b \in B$. If $g(b) = a$, then $f(a) = f(g(b)) = b$. If $f(a) = b$, then $g(b) = g(f(a)) = a$. So $(b, a)$ is in the graph of $g$ exactly when $(a, b)$ is in the graph of $f$.

> **NOTE:**
>
> **Theorem 2 (The graph of a composition is a composition of graphs)** Let $g : A \to B$ and $f : B \to C$ be functions ([Definition 1 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)), and write $\Gamma_f$ for the graph ([Definition 10 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph)) of $f$. Then the graph of the composition $f \circ g$ ([Definition 15 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition)) is the composition of relations ([Definition: Composition of relations](../chapters/relation-composition.llms.md#def-relation-composition))
>
> $$\Gamma_{f \circ g} = \Gamma_f \circ \Gamma_g.$$

> **NOTE:**
>
> *Proof*. Let $a \in A$ and $c \in C$. By the definition of composition of relations, $(a, c) \in \Gamma_f \circ \Gamma_g$ exactly when some $b \in B$ has $(a, b) \in \Gamma_g$ and $(b, c) \in \Gamma_f$, that is, $b = g(a)$ and $c = f(b)$. Only $b = g(a)$ can work, so this holds exactly when $c = f(g(a)) = (f \circ g)(a)$, which is when $(a, c) \in \Gamma_{f \circ g}$.

> **NOTE:**
>
> **Example 3 (Composing functions of strings and games)**  
>
> - Let $\operatorname{pad} : {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ put a 0 at the end of a string, so $\operatorname{pad}(s) = s 0$, the string $s$ followed by $0$. The order of a composition ([Definition 15 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition)) matters:
>
>   $$\begin{aligned}
>   (\operatorname{flip} \circ \operatorname{pad})(1) &= \operatorname{flip}(10) = 01,
>   \\
>   (\operatorname{pad} \circ \operatorname{flip})(1) &= \operatorname{pad}(0) = 00.
>   \end{aligned}$$
>
> - $\operatorname{len}(\operatorname{dup}(s)) = 2 \operatorname{len}(s)$ for every $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$, so $\operatorname{len} \circ \operatorname{dup}$ doubles the length of a string.
>
> - The graph of $b$ is $B$, so by [Theorem 2](#thm-composition-graph) the graph of $b \circ b$ is $B \circ B = B^2$, which is $B^{-1}$ by [Example: Powers of “beats”](../chapters/relation-composition.llms.md#exm-relation-power). By [Theorem 1](#thm-inverse-bijective), $B^{-1}$ is also the graph of $b^{-1}$, and by [Theorem: Functions are relations with one output per input](../chapters/functions-as-relations.llms.md#thm-function-relation) only one function has that graph, so $b \circ b = b^{-1}$, the inverse function of [Example 2](#exm-inverse-strings): the element that $a$’s victim beats is the element that beats $a$.

# Definitions on this page

- [Definition 1 (Identity function)](#def-identity-function)

# References

Wikipedia contributors. 2026. *Identity Function — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Identity_function>.

Back to top
