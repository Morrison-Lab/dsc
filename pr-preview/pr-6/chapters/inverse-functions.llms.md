# Inverse Functions and Composition

Code

The identity function, inverse functions, and composing functions

Published

Last modified: 2026-12-08 15:42:21 (PST)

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
> **Definition 1 (Identity function)** The **identity function** on a set $A$ ([Wikipedia contributors 2026c](#ref-wikipedia_identity_function)) is the function $\operatorname{id}_A : A \to A$ ([Definition: Function, map, mapping, transformation](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function)) with $\operatorname{id}_A(a) = a$ for every $a \in A$.

> **NOTE:**
>
> **Example 1 (Identity functions)**  
>
> - Flipping twice is the identity function ([Definition 1](#def-identity-function)) on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$: $\operatorname{flip}(\operatorname{flip}(s)) = s$ for every $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$, as [Solution 1](#sol-flip-twice) found for $s = 0110$.
> - The graph ([Definition: Graph of a function](../chapters/functions-as-relations.llms.md#def-graph)) of $\operatorname{id}_G$ is the relation $B^3$ of [Example: Powers of “beats”](../chapters/relation-composition.llms.md#exm-relation-power), which relates each element of $G$ to itself.

> **NOTE:**
>
> **Definition 2 (Inverse function)** Let $f : A \to B$ be a [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function). A function $g : B \to A$ is the **inverse function** ([Wikipedia contributors 2026d](#ref-wikipedia_inverse_function)) of $f$, written $f^{-1}$, if both
>
> - $g(f(a)) = a$ for every $a \in A$, and
> - $f(g(b)) = b$ for every $b \in B$.
>
> A function that has an inverse function is **invertible**.

> **NOTE:**
>
> *Remark 1* ($f^{-1}$ is not $1/f$). The $-1$ in $f^{-1}$ does not mean a reciprocal: $f^{-1}(b)$ is the input that $f$ maps to $b$, not $\frac{1}{f(b)}$. For example, with $f(x) = 2x$ on $\mathbb{R}$, $f^{-1}(4) = 2$, but $\frac{1}{f(4)} = \frac{1}{8}$.

> **NOTE:**
>
> **Example 2 (Inverse functions of strings and games)**  
>
> - $\operatorname{flip}$ is its own inverse function ([Definition 2](#def-inverse-function)), $\operatorname{flip}^{-1} = \operatorname{flip}$, since $\operatorname{flip}(\operatorname{flip}(s)) = s$ for every $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ ([Example 1](#exm-identity-function)).
> - The function $b : G \to G$ of [Example: Relations that are functions and relations that are not](../chapters/functions-as-relations.llms.md#exm-function-or-not) has the inverse function “the element that beats $a$”, with $b^{-1}(\text{scissors}) = \text{rock}$, $b^{-1}(\text{paper}) = \text{scissors}$ and $b^{-1}(\text{rock}) = \text{paper}$. Its graph is the inverse relation $B^{-1}$ of [Example: Reversing pairs](../chapters/relation-composition.llms.md#exm-inverse-relation).
> - The function $\operatorname{len}_K$ of [Example: The graph of a length function](../chapters/functions-as-relations.llms.md#exm-graph-length) has no inverse function, since an inverse $g$ would need $g(4)$ to be cond, list and cons at once.

> **NOTE:**
>
> **Example 3 (An invertible function, and one that is not)**  
>
> - Let $f : \mathbb{R}\to \mathbb{R}$ with $f(x) = 2x + 1$. Its inverse function is $f^{-1}(y) = \frac{y - 1}{2}$. For example, $f(3) = 7$ and
>
>   $$\begin{aligned}
>   f^{-1}(7) &= \frac{7 - 1}{2} \\
>   &= 3.
>   \end{aligned}$$
>
> - Let $h : \mathbb{R}\to \mathbb{R}$ with $h(x) = x^2$. Then $h(-2) = 4$ and $h(2) = 4$, so an inverse function would need $h^{-1}(4)$ to equal both $-2$ and $2$. So $h$ is not invertible.

Show code

``` downlit
x_f <- seq(-2, 4, length.out = 101)
x_inverse <- seq(-3, 9, length.out = 101)
lines_data <- data.frame(
  x = c(x_f, x_inverse, x_inverse),
  y = c(2 * x_f + 1, (x_inverse - 1) / 2, x_inverse),
  curve = rep(
    c("f", "inverse of f", "y = x"),
    times = c(length(x_f), length(x_inverse), length(x_inverse))
  )
)
marked <- data.frame(x = c(3, 7), y = c(7, 3))
labels_data <- data.frame(
  x = c(1.2, 7, 7.5),
  y = c(5.2, 0.6, 8.2),
  label = c("f", "inverse of f", "y = x")
)

inverse_function_plot <- ggplot2::ggplot() +
  ggplot2::geom_line(
    data = lines_data,
    ggplot2::aes(x = x, y = y, colour = curve, linetype = curve)
  ) +
  ggplot2::geom_point(data = marked, ggplot2::aes(x = x, y = y), size = 3) +
  ggplot2::geom_text(
    data = labels_data,
    ggplot2::aes(x = x, y = y, label = label)
  ) +
  ggplot2::coord_fixed(xlim = c(-3, 9), ylim = c(-3, 9)) +
  ggplot2::scale_colour_manual(
    values = c("f" = "#0072B2", "inverse of f" = "#D55E00", "y = x" = "grey40")
  ) +
  ggplot2::scale_linetype_manual(
    values = c("f" = "solid", "inverse of f" = "solid", "y = x" = "dashed")
  ) +
  ggplot2::labs(x = "Input, x", y = "Output, y") +
  ggplot2::theme_minimal() +
  ggplot2::theme(legend.position = "none")

if (knitr::is_html_output()) {
  htmltools::div(
    role = "img",
    `aria-label` = fig_alt,
    plotly::ggplotly(inverse_function_plot)
  )
} else {
  inverse_function_plot
}
```

Figure 1: The [graph](../chapters/functions-as-relations.llms.md#def-graph) of the [inverse function](#def-inverse-function) $f^{-1}$ of $f(x) = 2x + 1$ is the graph of $f$ reflected across the line $y = x$, so $(3, 7)$ becomes $(7, 3)$.

Show code

``` downlit
x_square <- seq(-3, 3, length.out = 101)
square_data <- data.frame(x = x_square, y = x_square^2)
marked <- data.frame(x = c(-2, 2), y = c(4, 4))

not_invertible_plot <- ggplot2::ggplot() +
  ggplot2::geom_hline(yintercept = 4, colour = "grey40", linetype = "dotted") +
  ggplot2::geom_line(
    data = square_data,
    ggplot2::aes(x = x, y = y),
    colour = "#0072B2"
  ) +
  ggplot2::geom_point(data = marked, ggplot2::aes(x = x, y = y), size = 3) +
  ggplot2::annotate("text", x = -2.8, y = 4.6, label = "y = 4") +
  ggplot2::scale_x_continuous(breaks = -3:3) +
  ggplot2::labs(x = "Input, x", y = "Output, h(x) = x^2") +
  ggplot2::theme_minimal()

if (knitr::is_html_output()) {
  htmltools::div(
    role = "img",
    `aria-label` = fig_alt,
    plotly::ggplotly(not_invertible_plot)
  )
} else {
  not_invertible_plot
}
```

Figure 2: The horizontal line $y = 4$ meets the [graph](../chapters/functions-as-relations.llms.md#def-graph) of $h(x) = x^2$ twice, at $x = -2$ and $x = 2$, so $h$ has no [inverse function](#def-inverse-function).

> **NOTE:**
>
> **Theorem 1 (A function has an inverse exactly when it is a bijection)** A function $f : A \to B$ ([Definition: Function, map, mapping, transformation](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function)) has an inverse function ([Definition 2](#def-inverse-function)) if and only if $f$ is bijective ([Definition: Bijective function (bijection)](../chapters/functions-as-relations.llms.md#def-bijective)). The graph ([Definition: Graph of a function](../chapters/functions-as-relations.llms.md#def-graph)) of the inverse function is then the inverse relation ([Definition: Inverse relation (converse relation)](../chapters/relation-composition.llms.md#def-inverse-relation)) of the graph of $f$.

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
> **Definition 3 (Composition)** Let $g : A \to B$ and $f : B \to C$ be [functions](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function). The **composition** ([Wikipedia contributors 2026b](#ref-wikipedia_function_composition)) of $f$ and $g$ is the function $f \circ g : A \to C$ defined by
>
> $$(f \circ g)(a) \stackrel{\text{def}}{=}f(g(a)) \quad \text{for each } a \in A.$$

> **NOTE:**
>
> **Definition 4 (Inner function)** In a composition $f \circ g$ ([Definition 3](#def-composition)), $g$ is the **inner function**, applied first.

> **NOTE:**
>
> **Definition 5 (Outer function)** In a composition $f \circ g$ ([Definition 3](#def-composition)), $f$ is the **outer function**, applied to the result.

> **NOTE:**
>
> **Theorem 2 (The graph of a composition is a composition of graphs)** Let $g : A \to B$ and $f : B \to C$ be functions ([Definition: Function, map, mapping, transformation](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function)), and write $\Gamma_f$ for the graph ([Definition: Graph of a function](../chapters/functions-as-relations.llms.md#def-graph)) of $f$. Then the graph of the composition $f \circ g$ ([Definition 3](#def-composition)) is the composition of relations ([Definition: Composition of relations](../chapters/relation-composition.llms.md#def-relation-composition))
>
> $$\Gamma_{f \circ g} = \Gamma_f \circ \Gamma_g.$$

> **NOTE:**
>
> *Proof*. Let $a \in A$ and $c \in C$. By the definition of composition of relations, $(a, c) \in \Gamma_f \circ \Gamma_g$ exactly when some $b \in B$ has $(a, b) \in \Gamma_g$ and $(b, c) \in \Gamma_f$, that is, $b = g(a)$ and $c = f(b)$. Only $b = g(a)$ can work, so this holds exactly when $c = f(g(a)) = (f \circ g)(a)$, which is when $(a, c) \in \Gamma_{f \circ g}$.

> **NOTE:**
>
> **Example 4 (Composing functions of strings and games)**  
>
> - Let $\operatorname{pad} : {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ put a 0 at the end of a string, so $\operatorname{pad}(s) = s 0$, the string $s$ followed by $0$. The order of a composition ([Definition 3](#def-composition)) matters:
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

> **NOTE:**
>
> **Example 5 (The order of composition matters)** Let $g : \mathbb{R}\to \mathbb{R}$ with $g(x) = x + 1$, and $f : \mathbb{R}\to \mathbb{R}$ with $f(x) = x^2$.
>
> - $$\begin{aligned}
>   (f \circ g)(2) &= f(g(2)) \\
>   &= f(3) \\
>   &= 9:
>   \end{aligned}$$
>
>   $g$ is the inner function, and $f$ is the outer function.
>
> - $$\begin{aligned}
>   (g \circ f)(2) &= g(f(2)) \\
>   &= g(4) \\
>   &= 5:
>   \end{aligned}$$
>
>   now $f$ is the inner function, and $g$ is the outer function.
>
> Since $9 \ne 5$, $f \circ g$ and $g \circ f$ are different functions.

Show code

``` downlit
x_grid <- seq(-3, 3, length.out = 241)
fg_label <- "f(g(x)) = (x + 1)^2"
gf_label <- "g(f(x)) = x^2 + 1"
compositions <- data.frame(
  x = rep(x_grid, 2),
  composition = rep(c(fg_label, gf_label), each = length(x_grid)),
  value = c((x_grid + 1)^2, x_grid^2 + 1)
)
at_two <- data.frame(
  x = 2,
  composition = c(fg_label, gf_label),
  value = c(9, 5)
)

composition_plot <- ggplot2::ggplot() +
  ggplot2::geom_line(
    data = compositions,
    ggplot2::aes(x = x, y = value, colour = composition)
  ) +
  ggplot2::geom_point(
    data = at_two,
    ggplot2::aes(x = x, y = value, colour = composition),
    size = 3
  ) +
  ggplot2::geom_text(
    data = at_two,
    ggplot2::aes(x = x, y = value, label = value),
    nudge_x = -0.3,
    nudge_y = 0.5
  ) +
  ggplot2::scale_colour_manual(values = c("#0072B2", "#D55E00")) +
  ggplot2::labs(x = "Input, x", y = "Output, value", colour = NULL) +
  ggplot2::theme_minimal() +
  ggplot2::theme(legend.position = "bottom")

if (knitr::is_html_output()) {
  htmltools::div(
    role = "img",
    `aria-label` = fig_alt,
    plotly::ggplotly(composition_plot) |>
      plotly::layout(legend = list(orientation = "h", y = -0.2))
  )
} else {
  composition_plot
}
```

Figure 3: The [compositions](#def-composition) $f \circ g$ and $g \circ f$ of [Example 5](#exm-composition) are different [functions](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function). At $x = 2$ they take the [values](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-value) $9$ and $5$.

> **NOTE:**
>
> **Definition 6 (Operation)** For a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$ and $k \in {\mathbb{Z}_{> 0}}$, an **operation** ([Wiktionary](https://en.wiktionary.org/wiki/operation)) $g$ on $S$ with $k$ [inputs](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-argument) is a [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function) from the [Cartesian product](https://morrison-lab.github.io/mcs/chapters/sets.html#def-cartesian-product-many) of $k$ copies of $S$ to $S$ ([Wikipedia contributors 2026f](#ref-wikipedia_operation_mathematics)):
>
> $$g: \underbrace{S \times \cdots \times S}_{k \text{ copies}} \to S \tag{1}$$
>
> So $g$ takes $k$ elements of $S$ and returns an element of $S$.

> **NOTE:**
>
> **Example 6 (Operations with one and two inputs)**  
>
> - Addition of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) is an [operation](#def-operation) on $\mathbb{R}$ with $2$ inputs: it takes $x, y \in \mathbb{R}$ and returns $x + y \in \mathbb{R}$.
> - Negation is an operation on $\mathbb{R}$ with $1$ input: it takes $x \in \mathbb{R}$ and returns $-x \in \mathbb{R}$.
> - [Union](https://morrison-lab.github.io/mcs/chapters/sets.html#def-union) is an operation with $2$ inputs on the [power set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-power-set) ${\mathcal{P}\mathopen{}\left(A\right)\mathclose{}}$ of a set $A$: the union of two [subsets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-subset) of $A$ is again a subset of $A$.

> **NOTE:**
>
> *Remark 2* (One symbol for matching operations on different sets). An [operation](#def-operation) is defined on one set, so addition of pairs of real numbers and addition of triples of real numbers (2-[tuples](https://morrison-lab.github.io/mcs/chapters/sets.html#def-tuple) and 3-tuples) are two different operations. They follow the same rule, entry by entry, so they are written with the same symbol $+$. [Vector addition](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-vector-addition) takes both inputs from one set $\mathbb{R}^n$, so it is a [family](https://morrison-lab.github.io/mcs/chapters/sets.html#def-indexed-family) of operations, one for each $n$, and the family is often written and discussed as if it were one operation.

> **NOTE:**
>
> **Definition 7 (Closed under an operation)** A set $A$ is **closed under** ([Wikipedia contributors 2026a](#ref-wikipedia_closure_mathematics)) an operation, such as addition of numbers or union of sets, if applying the operation to elements of $A$ always gives an element of $A$. This property is called closure under the operation.

> **NOTE:**
>
> **Example 7 (Closed and not closed)**  
>
> - The [even](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-even-odd) integers are closed under addition: for example, $2 + 4 = 6$ is even, and $2m + 2n = 2(m + n)$ is even for all integers $m$ and $n$.
> - The odd integers are not closed under addition: $1$ and $3$ are odd, but $1 + 3 = 4$ is even.
> - The [collection](https://morrison-lab.github.io/mcs/chapters/sets.html#def-collection) of all [subsets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-subset) of a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S$ is closed under [union](https://morrison-lab.github.io/mcs/chapters/sets.html#def-union): the union of two subsets of $S$ is again a [subset](https://morrison-lab.github.io/mcs/chapters/sets.html#def-subset) of $S$.

> **NOTE:**
>
> **Definition 8 (Logistic function, sigmoid, expit)** The **logistic function**, also called the **sigmoid** or **expit**, is the [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function) $\operatorname{expit}: \mathbb{R}\to (0, 1)$ with ([Wikipedia contributors 2026e](#ref-wikipedia_logistic_function))
>
> $${\operatorname{expit}\mathopen{}\left(\eta\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{1}{1 + \text{e}^{-\eta}}.$$

> **NOTE:**
>
> **Example 8 (Values of the logistic function)** The [logistic function](#def-logistic-function) at $\eta= -2$, $\eta= 0$ or $\eta= 2$ has these [values](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-value):
>
> ``` downlit
> eta <- c(-2, 0, 2)
> data.frame(eta = eta, sigmoid = 1 / (1 + exp(-eta)))
> ```
>
> The [value](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-value) at $\eta= 0$ is $1 / (1 + \text{e}^{-0}) = 1/2$. The values at $\pm 2$ add to 1; each lies in $(0, 1)$.

Show code

``` downlit
# the Greek letter eta, written as a code point to keep this file ASCII
eta_symbol <- intToUtf8(0x3b7)
eta_grid <- seq(-6, 6, length.out = 241)
logistic_curve <- data.frame(eta = eta_grid, sigmoid = plogis(eta_grid))
logistic_points <- data.frame(eta = c(-2, 0, 2), sigmoid = plogis(c(-2, 0, 2)))
logistic_points$label <- sprintf("%.3f", logistic_points$sigmoid)

logistic_function_plot <- ggplot2::ggplot() +
  ggplot2::geom_hline(
    yintercept = c(0, 1),
    linetype = "dotted",
    colour = "grey50"
  ) +
  ggplot2::geom_line(
    data = logistic_curve,
    ggplot2::aes(x = eta, y = sigmoid),
    colour = "#0072B2"
  ) +
  ggplot2::geom_point(
    data = logistic_points,
    ggplot2::aes(x = eta, y = sigmoid),
    size = 3,
    colour = "#D55E00"
  ) +
  ggplot2::geom_text(
    data = logistic_points,
    ggplot2::aes(x = eta, y = sigmoid, label = label),
    nudge_x = 0.2,
    nudge_y = -0.06,
    hjust = 0
  ) +
  ggplot2::scale_x_continuous(breaks = seq(-6, 6, 2)) +
  ggplot2::labs(
    x = paste0("Log-odds, ", eta_symbol),
    y = paste0("Probability, logistic(", eta_symbol, ")")
  ) +
  ggplot2::theme_minimal()

if (knitr::is_html_output()) {
  htmltools::div(
    role = "img",
    `aria-label` = fig_alt,
    plotly::ggplotly(logistic_function_plot)
  )
} else {
  logistic_function_plot
}
```

Figure 4: The [logistic function](#def-logistic-function) for $\eta$ from $-6$ to $6$. Its [values](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-value) lie strictly between $0$ and $1$, and the marked points are the values at $\eta= -2$, $0$ and $2$ from [Example 8](#exm-logistic-function).

# Definitions on this page

- [Definition 1 (Identity function)](#def-identity-function)
- [Definition 2 (Inverse function)](#def-inverse-function)
- [Definition 3 (Composition)](#def-composition)
- [Definition 4 (Inner function)](#def-inner-function)
- [Definition 5 (Outer function)](#def-outer-function)
- [Definition 6 (Operation)](#def-operation)
- [Definition 7 (Closed under an operation)](#def-closed-under)
- [Definition 8 (Logistic function, sigmoid, expit)](#def-logistic-function)

# References

Wikipedia contributors. 2026a. *Closure (Mathematics) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Closure_(mathematics)>.

Wikipedia contributors. 2026b. *Function Composition — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Function_composition>.

Wikipedia contributors. 2026c. *Identity Function — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Identity_function>.

Wikipedia contributors. 2026d. *Inverse Function — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Inverse_function>.

Wikipedia contributors. 2026e. *Logistic Function — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Logistic_function>.

Wikipedia contributors. 2026f. *Operation (Mathematics) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Operation_(mathematics)>.

Back to top
