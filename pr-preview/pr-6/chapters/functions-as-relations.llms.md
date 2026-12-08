# Functions as Relations

Code

A function as a relation with one output for each input, and injective, surjective and bijective functions

Published

Last modified: 2026-12-08 15:42:21 (PST)

> **NOTE:**
>
> These come from Kameron Decker Harris’s Fall 2026 lecture notes on relations:
>
> - a function from $A$ to $B$ as a relation that relates each element of $A$ to exactly one element of $B$;
> - the domain, codomain and range of a function;
> - injective, surjective and bijective functions.
>
> The exercises, the other examples, the Racket functions and the proofs are new.

# 1 Functions as relations

> **NOTE:**
>
> **Exercise 1 (How many does each one beat?)** In the relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats), how many elements of $G$ does each element of $G$ beat?

> **NOTE:**
>
> *Solution 1*. Exactly one each: rock beats only scissors, paper beats only rock, and scissors beats only paper. So “the element that $a$ beats” names one element of $G$ for each $a \in G$, which is what a function ([Definition: Function, map, mapping, transformation](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function)) from $G$ to $G$ does.

> **NOTE:**
>
> **Definition 1 (Domain)** The **domain** ([Wikipedia contributors 2026c](#ref-wikipedia_domain_of_a_function)) of a [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function) $f : A \to B$ is the set $A$ of elements that $f$ assigns values to.

> **NOTE:**
>
> **Definition 2 (Codomain)** The **codomain** ([Wikipedia contributors 2026b](#ref-wikipedia_codomain)) of a [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function) $f : A \to B$ is the set $B$ that its values are required to lie in.

> **NOTE:**
>
> **Definition 3 (Graph of a function)** The **graph** ([Wikipedia contributors 2026d](#ref-wikipedia_graph_of_a_function)) of a [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function) $f : A \to B$ is the set of [ordered pairs](https://morrison-lab.github.io/mcs/chapters/sets.html#def-ordered-pair) $(a, f(a))$, one for each element $a$ of its domain:
>
> $${\mathopen{}\left\{(a, f(a)) : a \in A\right\}\mathclose{}}$$

> **NOTE:**
>
> **Example 1 (The graph of a length function)** Let $\operatorname{len}_K : K \to \mathbb{N}$ ([Definition: Function, map, mapping, transformation](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function), [Definition: Natural numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-natural-numbers)) give the length of each word of the set $K$ of [Exercise: Words of the same length](../chapters/equivalence-relations.llms.md#exr-same-length), so $\operatorname{len}_K(a) = \operatorname{len}(a)$, as in [Example: Having the same length is an equivalence relation](../chapters/equivalence-relations.llms.md#exm-same-length). Its [domain](#def-domain) is $K$ and its [codomain](#def-codomain) is $\mathbb{N}$. Its graph ([Definition 3](#def-graph)) is the set of six pairs
>
> $${\mathopen{}\left\{(\text{if}, 2), (\text{let}, 3), (\text{cond}, 4), (\text{list}, 4), (\text{cons}, 4), (\text{define}, 6)\right\}\mathclose{}},$$
>
> a subset of $K \times \mathbb{N}$, and so a relation from $K$ to $\mathbb{N}$ ([Definition: Relation from one set to another](../chapters/relations.llms.md#def-binary-relation)). Each word appears as the first entry of exactly one pair.

> **NOTE:**
>
> *Remark 1* (Two uses of the word “graph”). The graph of a function ([Definition 3](#def-graph)) is a set of ordered pairs: the relation that the function gives. The directed graph of a relation ([Definition: Directed graph of a relation](../chapters/relations.llms.md#def-relation-digraph)) is a drawing of a relation on a set, with points and arrows. The two share a word but are different things. For a function from a set to itself, the directed graph of its graph draws one arrow from each point.

> **NOTE:**
>
> **Example 2 (The graph of a function on three points)** Let $f : {\mathopen{}\left\{-1, 0, 2\right\}\mathclose{}} \to \mathbb{R}$ with $f(a) = a^2$. Then $f(-1) = 1$, $f(0) = 0$, and $f(2) = 4$, so the graph of $f$ is ${\mathopen{}\left\{(-1, 1), (0, 0), (2, 4)\right\}\mathclose{}}$. The pair $(1, 1)$ is not in the graph, because $1$ is not in the domain of $f$.

Show code

``` downlit
graph_points <- data.frame(a = c(-1, 0, 2), value = c(-1, 0, 2)^2)
parabola <- data.frame(a = seq(-1.5, 2.5, length.out = 201))
parabola$value <- parabola$a^2

graph_three_points_plot <- ggplot2::ggplot() +
  ggplot2::geom_line(
    data = parabola,
    ggplot2::aes(x = a, y = value),
    colour = "grey80"
  ) +
  ggplot2::geom_point(
    data = graph_points,
    ggplot2::aes(x = a, y = value, colour = "in the graph"),
    size = 3
  ) +
  ggplot2::geom_point(
    data = data.frame(a = 1, value = 1),
    ggplot2::aes(x = a, y = value, colour = "not in the graph"),
    shape = 1,
    size = 3,
    stroke = 1.2
  ) +
  ggplot2::scale_colour_manual(
    values = c("in the graph" = "#0072B2", "not in the graph" = "#D55E00")
  ) +
  ggplot2::scale_x_continuous(breaks = -1:2) +
  ggplot2::labs(x = "Input, a", y = "Output, f(a) = a^2", colour = NULL) +
  ggplot2::theme_minimal() +
  ggplot2::theme(legend.position = "bottom")

if (knitr::is_html_output()) {
  htmltools::div(
    role = "img",
    `aria-label` = fig_alt,
    plotly::ggplotly(graph_three_points_plot) |>
      plotly::layout(legend = list(orientation = "h", y = -0.2))
  )
} else {
  graph_three_points_plot
}
```

Figure 1: The [graph](#def-graph) of $f(a) = a^2$ on the [domain](#def-domain) ${\mathopen{}\left\{-1, 0, 2\right\}\mathclose{}}$. The pair $(1, 1)$ lies on the curve $y = a^2$ but not in the graph of $f$, because $1$ is not in the domain.

Show code

``` downlit
rolls <- data.frame(roll = 1:6, double = 2 * (1:6))

doubling_die_plot <- ggplot2::ggplot(rolls) +
  ggplot2::aes(x = roll, y = double) +
  ggplot2::geom_segment(
    ggplot2::aes(xend = 0, yend = double),
    linetype = "dotted",
    colour = "grey50"
  ) +
  ggplot2::geom_point(
    ggplot2::aes(colour = "graph of f"),
    size = 3
  ) +
  ggplot2::geom_point(
    ggplot2::aes(x = 0, colour = "image of f"),
    shape = 15,
    size = 3
  ) +
  ggplot2::scale_x_continuous(breaks = 0:6, limits = c(0, 6)) +
  ggplot2::scale_y_continuous(breaks = seq(0, 12, 2), limits = c(0, 12)) +
  ggplot2::scale_colour_manual(
    values = c("graph of f" = "#0072B2", "image of f" = "#D55E00")
  ) +
  ggplot2::labs(
    x = "Input, a (the roll)",
    y = "Output, f(a) = 2a",
    colour = NULL
  ) +
  ggplot2::theme_minimal() +
  ggplot2::theme(legend.position = "bottom")

if (knitr::is_html_output()) {
  htmltools::div(
    role = "img",
    `aria-label` = fig_alt,
    plotly::ggplotly(doubling_die_plot) |>
      plotly::layout(legend = list(orientation = "h", y = -0.2))
  )
} else {
  doubling_die_plot
}
```

Figure 2: The [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function) $f(a) = 2a$ on the die rolls. The six points are the [graph](#def-graph) of $f$. The markers on the vertical axis are the [image of](#def-image) $f$: only the multiples of $2$ from $2$ to $12$ are [values](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-value) of $f$, though the [codomain](#def-codomain) is all of $\mathbb{R}$.

> **NOTE:**
>
> *Remark 2* (The graph of a real function is a curve). For a function $f : \mathbb{R}\to \mathbb{R}$, the graph is a curve in the plane, with $a$ on the horizontal axis and $f(a)$ on the vertical axis.

Show code

``` downlit
curve_data <- data.frame(a = seq(-2.5, 2.5, length.out = 201))
curve_data$value <- curve_data$a^2
marked <- data.frame(a = c(-1, 0, 2), value = c(-1, 0, 2)^2)
marked$label <- sprintf("(%d, %d)", marked$a, marked$value)

graph_real_function_plot <- ggplot2::ggplot() +
  ggplot2::geom_line(
    data = curve_data,
    ggplot2::aes(x = a, y = value),
    colour = "#0072B2"
  ) +
  ggplot2::geom_point(
    data = marked,
    ggplot2::aes(x = a, y = value),
    size = 3
  ) +
  ggplot2::geom_text(
    data = marked,
    ggplot2::aes(x = a, y = value, label = label),
    nudge_x = 0.35,
    nudge_y = 0.4
  ) +
  ggplot2::labs(x = "Input, a", y = "Output, f(a) = a^2") +
  ggplot2::theme_minimal()

if (knitr::is_html_output()) {
  htmltools::div(
    role = "img",
    `aria-label` = fig_alt,
    plotly::ggplotly(graph_real_function_plot)
  )
} else {
  graph_real_function_plot
}
```

Figure 3: The [graph](#def-graph) of $f(a) = a^2$ on all of $\mathbb{R}$ is the whole curve $y = a^2$, shown here for $-2.5 \le a \le 2.5$. Each point of the curve is a pair $(a, f(a))$; the three pairs from [Example 2](#exm-graph) are marked.

> **NOTE:**
>
> **Theorem 1 (Functions are relations with one output per input)** Let $A$ and $B$ be sets, and let $R$ be a relation from $A$ to $B$ ([Definition: Relation from one set to another](../chapters/relations.llms.md#def-binary-relation)). Then $R$ is the graph ([Definition 3](#def-graph)) of a function $f : A \to B$ ([Definition: Function, map, mapping, transformation](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function)) if and only if each $a \in A$ is related by $R$ to exactly one $b \in B$. That function is then the only one whose graph is $R$.

> **NOTE:**
>
> *Proof*. ($\Rightarrow$) Suppose $R = {\mathopen{}\left\{(a, f(a)) : a \in A\right\}\mathclose{}}$ for a function $f : A \to B$, and let $a \in A$. Then $a \mathrel{R} f(a)$. If also $a \mathrel{R} b$, then $(a, b) = (a', f(a'))$ for some $a' \in A$, so $a' = a$ and $b = f(a)$ ([Definition: Ordered pair](https://morrison-lab.github.io/mcs/chapters/sets.html#def-ordered-pair)). So $f(a)$ is the only element of $B$ related to $a$.
>
> ($\Leftarrow$) Suppose each $a \in A$ is related to exactly one element of $B$, and let $f(a)$ be that element. Then $f$ assigns exactly one element of $B$ to each $a \in A$, so it is a function $f : A \to B$. Its graph is $R$, since $(a, b) \in R$ exactly when $b$ is the element related to $a$, which is $f(a)$.
>
> Two functions $f, g : A \to B$ with the same graph $R$ have $f(a) = g(a)$ for every $a \in A$, since each is the one element related to $a$ by $R$. So they are the same function.

> **NOTE:**
>
> *Remark 3* (What a function is fundamentally). [Definition: Function, map, mapping, transformation](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function) defines what a function *does*: it assigns an output to each input. In formal set theory, what a function *is* is described in terms of [ordered pairs](https://morrison-lab.github.io/mcs/chapters/sets.html#def-ordered-pair) and its graph ([Definition 3](#def-graph)): the set of pairs $G = {\mathopen{}\left\{(a, f(a)) : a \in A\right\}\mathclose{}} \subseteq A \times B$. Authors define a function formally in one of two ways:
>
> 1.  **As its graph** ([Halmos 1974, sec. 8](#ref-halmos1974naive), p. 30): a function is a subset of $A \times B$ containing exactly one pair $(a, b)$ for each $a \in A$, where $b = f(a)$, and the statement $f(a) = b$ is notation for $(a, b) \in f$. Under this convention, the codomain $B$ is specified alongside the graph in the declaration $f : A \to B$.
> 2.  **As a triple** $(A, B, G)$: the function consists of the domain $A$, the codomain $B$, and the graph $G \subseteq A \times B$. This explicit packaging retains the codomain $B$ as part of the function itself, distinguishing functions that have the same graph but different codomains (such as a function mapping into $\mathbb{R}$ versus into integers).
>
> For example, the die-doubling function in [Example: Doubling a die roll](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#exm-function) has the graph of six ordered pairs ${\mathopen{}\left\{(1, 2), (2, 4), (3, 6), (4, 8), (5, 10), (6, 12)\right\}\mathclose{}}$.
>
> This distinction clarifies what a function is and is not:
>
> - **Not an algebraic formula:** A function is not fundamentally an equation or algebraic expression. While many functions are specified by a formula (such as $f(x) = x^2$), many others cannot be written in closed form (such as empirical measurements or a lookup table), yet every function has a well-defined set of input-output pairs.
> - **Not a curve:** A curve or plot is a geometric visualization of a function whose domain and codomain are subsets of $\mathbb{R}$, but functions can map between arbitrary sets (such as sets of words, matrices, or probability distributions).
> - **Sets of pairs with unique first entries:** Any subset of $A \times B$ in which no two distinct pairs share the same first element defines a function from the set of those first elements to $B$.
>
> In computer science, viewing a function as a set of key-value pairs corresponds directly to a **dictionary**, **lookup table**, or **hash map**. Evaluating an expression computes outputs on demand; caching computed outputs $(a, f(a))$ on demand to return on future calls without recomputing is known as **memoization**.

> **NOTE:**
>
> **Example 3 (Relations that are functions and relations that are not)**  
>
> - The relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) relates each element of $G$ to exactly one element, as [Solution 1](#sol-beats-one) found. By [Theorem 1](#thm-function-relation), it is the graph of a function $b : G \to G$, with $b(\text{rock}) = \text{scissors}$, $b(\text{scissors}) = \text{paper}$ and $b(\text{paper}) = \text{rock}$.
> - The relation $H$ of [Example: Words and their letters](../chapters/relations.llms.md#exm-word-letters) is not the graph of a function from $W$ to $L$, since cat is related to two letters, c and t.
> - The relation $P$ of [Example: Parents in a family](../chapters/relations.llms.md#exm-parent) is not the graph of a function from $F$ to $F$, for two reasons: Ada is related to two people, and Dev is related to none.

> **NOTE:**
>
> **Example 4 (Checking for one output per input in Racket)** `(for/sum ([x L]) body)` evaluates `body` once for each element `x` of the list `L`, and returns the sum of the values. With a finite relation stored as a list of pairs, as in [Exercise: Looking up a pair](../chapters/relation-properties.llms.md#exr-racket-member), `count-outputs` uses it to count the pairs whose first entry is `a`, and `function?` uses `for/and` ([Example: Checking properties in Racket](../chapters/relation-properties.llms.md#exm-racket-properties)) to check the condition of [Theorem 1](#thm-function-relation) for each element of the list `A`:
>
> ``` racket
> (define (count-outputs R a)
>   (for/sum ([p R])
>     (if (equal? (first p) a) 1 0)))
>
> (define (function? A R)
>   (for/and ([a A])
>     (= (count-outputs R a) 1)))
> ```
>
> Store the relation $B$ of [Example: The relation “beats”](../chapters/relations.llms.md#exm-beats) as in [Exercise: Looking up a pair](../chapters/relation-properties.llms.md#exr-racket-member):
>
> ``` racket
> (define beats
>   (list (list 'rock 'scissors)
>         (list 'scissors 'paper)
>         (list 'paper 'rock)))
> ```
>
> `(count-outputs beats a)` is 1 for each of the three elements, so `function?` returns `#t`, as [Example 3](#exm-function-or-not) found:
>
> ``` racket
> (count-outputs beats 'rock)
> ; 1
> (count-outputs beats 'paper)
> ; 1
> (count-outputs beats 'scissors)
> ; 1
> (function? (list 'rock 'paper 'scissors) beats)
> ; #t
> ```

> **NOTE:**
>
> **Definition 4 (Image)** The **image** ([Wikipedia contributors 2026e](#ref-wikipedia_image_mathematics)) of a [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function) $f : A \to B$ is the set of values that $f$ actually takes:
>
> $$f(A) \stackrel{\text{def}}{=}{\mathopen{}\left\{f(a) : a \in A\right\}\mathclose{}}$$
>
> For a single element $a \in A$, the value $f(a)$ is also called the **image of** $a$ under $f$.

> **NOTE:**
>
> **Example 5 (The images of two functions)**  
>
> - The function $\operatorname{len}_K : K \to \mathbb{N}$ of [Example 1](#exm-graph-length) has the image ([Definition 4](#def-image)) $\operatorname{len}_K(K) = {\mathopen{}\left\{2, 3, 4, 6\right\}\mathclose{}}$, the lengths that occur. Most natural numbers, such as 1 and 5, are in its codomain ([Definition 2](#def-codomain)) $\mathbb{N}$ but not in its image.
> - The function $b : G \to G$ of [Example 3](#exm-function-or-not) has [domain](#def-domain) and codomain $G$, and its image is all of $G$, since each element of $G$ is beaten by some element.

> **NOTE:**
>
> **Example 6 (Domain, codomain, and image of the doubled die roll)** For the function $f : {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}} \to \mathbb{R}$ with $f(a) = 2a$ from [Example: Doubling a die roll](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#exm-function):
>
> - the domain is ${\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$;
> - the codomain is $\mathbb{R}$;
> - the image is ${\mathopen{}\left\{2, 4, 6, 8, 10, 12\right\}\mathclose{}}$.
>
> The image is a subset of the codomain, and here a much smaller one: most real numbers, such as $3$ and $-1$, are not values of $f$.

> **NOTE:**
>
> **Definition 5 (Preimage, inverse image)** Let $f : A \to B$ be a [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function), and let $S$ be a [subset](https://morrison-lab.github.io/mcs/chapters/sets.html#def-subset) of $B$. The **preimage** ([Wikipedia contributors 2026e](#ref-wikipedia_image_mathematics)) (also called the **inverse image**) of $S$ under $f$ is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of elements of $A$ whose [values](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-value) are in $S$:
>
> $$f^{-1}(S) \stackrel{\text{def}}{=}{\mathopen{}\left\{a \in A : f(a) \in S\right\}\mathclose{}}$$

> **NOTE:**
>
> **Example 7 (The preimage of a set of doubled die rolls)** For the [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function) $f : {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}} \to \mathbb{R}$ with $f(a) = 2a$ from [Example: Doubling a die roll](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#exm-function), the [preimage](#def-preimage) of ${\mathopen{}\left\{4, 6\right\}\mathclose{}}$ is ${\mathopen{}\left\{2, 3\right\}\mathclose{}}$, because $f(2) = 4$ and $f(3) = 6$. The preimage of ${\mathopen{}\left\{3\right\}\mathclose{}}$ is the [empty set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-empty-set), because $2a = 3$ has no solution among the die rolls.

Show code

``` downlit
rolls <- data.frame(roll = 1:6, double = 2 * (1:6))
levels_shown <- data.frame(
  height = c(3, 4, 6),
  hits = c(
    "preimage is empty",
    "preimage contains a roll",
    "preimage contains a roll"
  )
)

preimage_plot <- ggplot2::ggplot() +
  ggplot2::geom_hline(
    data = levels_shown,
    ggplot2::aes(yintercept = height, linetype = hits),
    colour = "#D55E00"
  ) +
  ggplot2::geom_point(
    data = rolls,
    ggplot2::aes(x = roll, y = double),
    size = 3,
    colour = "#0072B2"
  ) +
  ggplot2::scale_x_continuous(breaks = 1:6) +
  ggplot2::scale_y_continuous(breaks = c(2, 3, 4, 6, 8, 10, 12)) +
  ggplot2::scale_linetype_manual(
    values = c(
      "preimage contains a roll" = "solid",
      "preimage is empty" = "dashed"
    )
  ) +
  ggplot2::labs(
    x = "Input, a (the roll)",
    y = "Output, f(a) = 2a",
    linetype = NULL
  ) +
  ggplot2::theme_minimal() +
  ggplot2::theme(legend.position = "bottom")

if (knitr::is_html_output()) {
  htmltools::div(
    role = "img",
    `aria-label` = fig_alt,
    plotly::ggplotly(preimage_plot) |>
      plotly::layout(legend = list(orientation = "h", y = -0.2))
  )
} else {
  preimage_plot
}
```

Figure 4: The [preimage](#def-preimage) of a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [values](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-value) is the set of rolls whose points lie at those heights. The heights $4$ and $6$ are reached at the rolls $2$ and $3$, so the preimage of ${\mathopen{}\left\{4, 6\right\}\mathclose{}}$ is ${\mathopen{}\left\{2, 3\right\}\mathclose{}}$. The height $3$ is reached by no roll, so its preimage is empty.

> **NOTE:**
>
> **Definition 6 (Range)** The word **range** of a [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function) $f : A \to B$ has two conflicting meanings, and sources use one or the other:
>
> - the [image](#def-image) of $f$, the set $f(A)$ of values that $f$ actually takes;
> - the [codomain](#def-codomain) of $f$, the set $B$ that its values are required to lie in.
>
> To avoid the ambiguity, these notes write “image” or “codomain” instead, and recommend that you do too ([Wikipedia contributors 2026g](#ref-wikipedia_range_of_a_function)).

> **NOTE:**
>
> **Example 8 (Two ranges of a squaring function)** For $f : \mathbb{R}\to \mathbb{R}$ with $f(a) = a^2$, “the range of $f$” could mean the image $[0, \infty)$ or the codomain $\mathbb{R}$. The image is always a subset of the codomain, because every value $f(a)$ lies in the codomain.

> **NOTE:**
>
> *Remark 4* (Image and range). Many sources call the [image](#def-image) the “range”, but others use “range” for the [codomain](#def-codomain). [Definition 6](#def-range) gives the two meanings and the terms these notes use instead.

> **NOTE:**
>
> **Exercise 2 (Writing a string twice)** Let ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ be the set of strings over the alphabet ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ ([Definition: String](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), [Definition: Alphabet](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-alphabet)), and let $\operatorname{dup} : {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ write a string twice: $\operatorname{dup}(s) = s s$, the string $s$ followed by $s$. For example, $\operatorname{dup}(01) = 0101$. Is there a string $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ with $\operatorname{dup}(s) = 010$?

> **NOTE:**
>
> *Solution 2*. No. If $s$ has $n$ symbols, then $\operatorname{dup}(s) = s s$ has $2n$ symbols, an even number. The string $010$ has 3 symbols, an odd number, so it is not $\operatorname{dup}(s)$ for any $s$. So $010$ is in the codomain ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ of $\operatorname{dup}$ but not in its image ([Definition 4](#def-image)).

> **NOTE:**
>
> **Definition 7 (Injective function (one-to-one function))** A function $f : A \to B$ ([Definition: Function, map, mapping, transformation](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function)) is **injective** ([Wikipedia contributors 2026f](#ref-wikipedia_injective_function)) (also called **one-to-one**) if, for all $a, a' \in A$, $f(a) = f(a')$ implies $a = a'$.

> **NOTE:**
>
> **Example 9 (Injective or not)** By its contrapositive ([Definition: Contrapositive](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive)), a function is injective ([Definition 7](#def-injective)) exactly when different inputs always give different outputs.
>
> - The function $\operatorname{dup}$ of [Exercise 2](#exr-dup-odd) is injective. Suppose $\operatorname{dup}(s) = \operatorname{dup}(t)$, so $s s = t t$. The two sides have the same length, so $s$ and $t$ have the same length $n$, and the first $n$ symbols of each side are $s$ on the left and $t$ on the right. So $s = t$.
> - The function $\operatorname{len}_K$ of [Example 1](#exm-graph-length) is not injective, since $\operatorname{len}_K(\text{cond}) = \operatorname{len}_K(\text{list}) = 4$ but $\text{cond} \ne \text{list}$.
> - The function $\operatorname{len} : {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to \mathbb{N}$ that gives the length of a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), its number of symbols, as for the length of a list ([Definition: Length of a list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list-length)), is not injective, since $\operatorname{len}(01) = \operatorname{len}(10) = 2$.

> **NOTE:**
>
> **Definition 8 (Surjective function (onto function))** A function $f : A \to B$ ([Definition: Function, map, mapping, transformation](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function)) is **surjective** ([Wikipedia contributors 2026h](#ref-wikipedia_surjective_function)) (also called **onto**) if, for every $b \in B$, there is some $a \in A$ with $f(a) = b$.

> **NOTE:**
>
> **Example 10 (Surjective or not)** A function is surjective ([Definition 8](#def-surjective)) exactly when its image ([Definition 4](#def-image)) is its whole codomain ([Definition 2](#def-codomain)).
>
> - The function $\operatorname{len} : {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to \mathbb{N}$ of [Example 9](#exm-injective-or-not) is surjective: for each $n \ge 0$, the string of $n$ zeros has length $n$.
> - The function $\operatorname{dup}$ of [Exercise 2](#exr-dup-odd) is not surjective, since $010$ is not in its image ([Solution 2](#sol-dup-odd)).
> - The function $\operatorname{len}_K$ of [Example 1](#exm-graph-length) is not surjective, since no word of $K$ has length 5.

> **NOTE:**
>
> **Definition 9 (Bijective function (bijection))** A function $f : A \to B$ ([Definition: Function, map, mapping, transformation](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function)) is **bijective** ([Wikipedia contributors 2026a](#ref-wikipedia_bijection)) (also called a **bijection**) if it is injective ([Definition 7](#def-injective)) and surjective ([Definition 8](#def-surjective)).

> **NOTE:**
>
> **Example 11 (Bijective or not)**  
>
> - Let $\operatorname{flip} : {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \to {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ change every 0 of a string to 1 and every 1 to 0, so that $\operatorname{flip}(0010) = 1101$. Flipping twice changes each symbol back, so $\operatorname{flip}(\operatorname{flip}(s)) = s$ for every $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$. It follows that $\operatorname{flip}$ is bijective ([Definition 9](#def-bijective)). It is injective, since $\operatorname{flip}(s) = \operatorname{flip}(t)$ gives $s = \operatorname{flip}(\operatorname{flip}(s)) = \operatorname{flip}(\operatorname{flip}(t)) = t$. It is surjective, since each $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ is $\operatorname{flip}(t)$ for $t = \operatorname{flip}(s)$.
> - The function $b : G \to G$ of [Example 3](#exm-function-or-not) is bijective: its three values are the three different elements of $G$.
> - The functions $\operatorname{dup}$, $\operatorname{len}$ and $\operatorname{len}_K$ of [Example 9](#exm-injective-or-not) are not bijective, since each fails to be injective or fails to be surjective.

# Definitions on this page

- [Definition 1 (Domain)](#def-domain)
- [Definition 2 (Codomain)](#def-codomain)
- [Definition 3 (Graph of a function)](#def-graph)
- [Definition 4 (Image)](#def-image)
- [Definition 5 (Preimage, inverse image)](#def-preimage)
- [Definition 6 (Range)](#def-range)
- [Definition 7 (Injective function (one-to-one function))](#def-injective)
- [Definition 8 (Surjective function (onto function))](#def-surjective)
- [Definition 9 (Bijective function (bijection))](#def-bijective)

# References

Halmos, Paul R. 1974. *Naive Set Theory*. Undergraduate Texts in Mathematics. Springer. <https://doi.org/10.1007/978-1-4757-1645-0>.

Wikipedia contributors. 2026a. *Bijection — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Bijection>.

Wikipedia contributors. 2026b. *Codomain — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Codomain>.

Wikipedia contributors. 2026c. *Domain of a Function — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Domain_of_a_function>.

Wikipedia contributors. 2026d. *Graph of a Function — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Graph_of_a_function>.

Wikipedia contributors. 2026e. *Image (Mathematics) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Image_(mathematics)>.

Wikipedia contributors. 2026f. *Injective Function — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Injective_function>.

Wikipedia contributors. 2026g. *Range of a Function — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Range_of_a_function>.

Wikipedia contributors. 2026h. *Surjective Function — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Surjective_function>.

Back to top
