# Expression Trees

Code

Expression trees, and the infix, prefix and postfix forms of an expression

Published

Last modified: 2026-12-08 16:07:18 (PST)

> **NOTE:**
>
> Expression trees, and the infix, prefix (Polish) and postfix (reverse Polish) forms of an expression, with parentheses needed only in the infix form, come from Kameron Decker Harris’s Fall 2026 lecture notes on trees. The examples, the exercises and the Racket functions are new.

# 1 Expression trees

> **NOTE:**
>
> **Exercise 1 (The last operation)** To compute $(7 - 2) \times (3 + 4 \times 2)$ by hand, which operation do you carry out last?

> **NOTE:**
>
> *Solution 1*. The multiplication between the two parenthesized parts. Both parts have to be computed before it: $7 - 2 = 5$, and, since multiplication comes before addition, $3 + 4 \times 2 = 3 + 8 = 11$. Then $5 \times 11 = 55$.

> **NOTE:**
>
> **Definition 1 (Parse tree)** The **parse tree** ([Wikipedia contributors 2026a](#ref-wikipedia_parse_tree)) of an [expression](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-expression) is the tree that shows how its symbols group into operations. Its leaves are the constants and variables of the expression, and each internal node is an operation applied to the nodes below it.

> **NOTE:**
>
> **Example 1 (The parse tree of a polynomial)** The [parse tree](#def-parse-tree) of $(a x + b)\,x + c$, with each operation having two children, is drawn in [Figure 1](#fig-parse-trees) (left) and written out as a list here:
>
> - the root $+$, whose children are
>   - the node $\times$, whose children are
>     - the node $+$, whose children are
>       - the node $\times$, whose children are the leaves $a$ and $x$,
>       - the leaf $b$;
>     - the leaf $x$;
>   - the leaf $c$.
>
> Read from the leaves up, the tree says to multiply $a$ by $x$, add $b$, multiply by $x$, and add $c$. The [expression](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-expression) $a x^2 + b x + c$ has a different tree ([Figure 1](#fig-parse-trees), right). Its root is the $+$ whose children are $a x^2 + b x$ and $c$, and the first of these is a $+$ whose children are $a x^2$ and $b x$.

Show code

``` downlit
# Each tree is a nested list: the first element is the node's label,
# and the remaining elements are its children.
times <- intToUtf8(215)
trees <- list(
  "(a * x + b) * x + c" = list(
    "+",
    list(times, list("+", list(times, "a", "x"), "b"), "x"),
    "c"
  ),
  "a * x^2 + b * x + c" = list(
    "+",
    list(
      "+",
      list(times, "a", list("^", "x", "2")),
      list(times, "b", "x")
    ),
    "c"
  )
)

# Leaves sit at consecutive x positions;
# each operation sits above the mean of its children.
layout_tree <- function(node, depth = 0, next_x = 0) {
  if (!is.list(node)) {
    return(list(
      nodes = data.frame(label = node, x = next_x, y = -depth, is_leaf = TRUE),
      edges = NULL,
      next_x = next_x + 1
    ))
  }
  nodes <- NULL
  edges <- NULL
  child_x <- numeric()
  for (child in node[-1]) {
    sub <- layout_tree(child, depth + 1, next_x)
    next_x <- sub$next_x
    child_x <- c(child_x, sub$nodes$x[1])
    edges <- rbind(
      edges,
      sub$edges,
      data.frame(
        x = NA_real_,
        y = -depth,
        xend = sub$nodes$x[1],
        yend = sub$nodes$y[1]
      )
    )
    nodes <- rbind(nodes, sub$nodes)
  }
  me <- data.frame(
    label = node[[1]],
    x = mean(child_x),
    y = -depth,
    is_leaf = FALSE
  )
  edges$x[is.na(edges$x)] <- me$x
  list(nodes = rbind(me, nodes), edges = edges, next_x = next_x)
}

laid_out <- lapply(trees, layout_tree)
tree_nodes <- do.call(rbind, Map(
  function(res, name) cbind(res$nodes, tree = name),
  laid_out,
  names(trees)
))
tree_edges <- do.call(rbind, Map(
  function(res, name) cbind(res$edges, tree = name),
  laid_out,
  names(trees)
))
tree_nodes$kind <- ifelse(tree_nodes$is_leaf, "leaf", "operation")
tree_nodes$tree <- factor(tree_nodes$tree, levels = names(trees))
tree_edges$tree <- factor(tree_edges$tree, levels = names(trees))

ggplot2::ggplot() +
  ggplot2::geom_segment(
    data = tree_edges,
    ggplot2::aes(x = x, y = y, xend = xend, yend = yend),
    colour = "grey50"
  ) +
  ggplot2::geom_label(
    data = tree_nodes,
    ggplot2::aes(x = x, y = y, label = label, fill = kind),
    size = 5,
    linewidth = 0
  ) +
  ggplot2::scale_fill_manual(
    values = c(operation = "#CCE5F6", leaf = "#F9DDBF")
  ) +
  ggplot2::facet_wrap(
    ~tree,
    scales = "free_x",
    labeller = ggplot2::label_parsed
  ) +
  ggplot2::labs(fill = "node type") +
  ggplot2::theme_void() +
  ggplot2::theme(
    legend.position = "bottom",
    strip.text = ggplot2::element_text(size = 12)
  )
```

[![Two parse trees, drawn with the root at the top. In the left tree the root plus has children times and the leaf c. That times has children plus and the leaf x. The plus below it has children times and the leaf b, and that times has the leaves a and x. In the right tree the root plus has children plus and the leaf c. That plus has two children, both times. The first times has the leaf a and a power node with leaves x and 2. The second times has the leaves b and x.](expression-trees_files/figure-html/parse-trees-plot-1.png)](expression-trees_files/figure-html/parse-trees-plot-1.png "Figure 1: The parse trees of (a x + b)\,x + c and a x^2 + b x + c. Each operation is a node with one child per argument, and the leaves are the symbols that are not operations. The caret is the power operation, which takes a base and an exponent.")

Figure 1: The [parse trees](#def-parse-tree) of $(a x + b)\,x + c$ and $a x^2 + b x + c$. Each operation is a node with one child per [argument](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-argument), and the leaves are the symbols that are not operations. The caret is the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) operation, which takes a [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) and an [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent).

> **NOTE:**
>
> *Remark 1* (Expressions, precedence and parse trees). An [expression](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-expression) does not say how to compute the [output](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-value) it fixes, and many [expressions](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-expression) [denote](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-denotes) the same [function](https://morrison-lab.github.io/mcs/chapters/functional-programming.html#def-function). A function is the input-output relationship itself; an expression is one way of writing it down.
>
> The rules of operator precedence (PEMDAS: parentheses, exponents, multiplication and division, addition and subtraction) decide how the symbols group. They turn the string into its parse tree ([Definition 1](#def-parse-tree)).

> **NOTE:**
>
> **Example 2 (The parse tree of** $(7 - 2) \times (3 + 4 \times 2)$) The parse tree ([Definition 1](#def-parse-tree)) of $(7 - 2) \times (3 + 4 \times 2)$ is the binary tree ([Definition: Binary tree](../chapters/binary-trees.llms.md#def-binary-tree))
>
> $$\operatorname{node}\mathopen{}\left(\times, \operatorname{node}\mathopen{}\left(-, \operatorname{single}(7), \operatorname{single}(2)\right)\mathclose{}, \operatorname{node}\mathopen{}\left(+, \operatorname{single}(3), \operatorname{node}\mathopen{}\left(\times, \operatorname{single}(4), \operatorname{single}(2)\right)\mathclose{}\right)\mathclose{}\right)\mathclose{},$$
>
> with $\operatorname{single}$ as in [Remark: Writing a binary tree with one vertex](../chapters/binary-trees.llms.md#rem-single), drawn in [Figure 2](#fig-expression). Its root is the last operation, found in [Solution 1](#sol-last-operation), its leaves ([Definition: Leaf](../chapters/rooted-trees.llms.md#def-tree-leaf)) are the numbers, and each internal vertex ([Definition: Internal vertex](../chapters/rooted-trees.llms.md#def-internal-vertex)) is an operation with its two operands as its subtrees. Two vertices have the label 2, and two have the label $\times$.
>
> [![A binary tree with root labeled times. Below the root to the left is minus, whose left and right children are 7 and 2. Below the root to the right is plus, whose left child is 3 and whose right child is times, whose children are 4 and 2.](../images/trees-expression.png)](../images/trees-expression.png "Figure 2: The parse tree of (7 - 2) \times (3 + 4 \times 2).")
>
> Figure 2: The parse tree of $(7 - 2) \times (3 + 4 \times 2)$.

> **NOTE:**
>
> *Remark 2* (Expression trees). A parse tree ([Definition 1](#def-parse-tree)) in which every operation has two operands is a binary tree ([Definition: Binary tree](../chapters/binary-trees.llms.md#def-binary-tree)) whose leaves ([Definition: Leaf](../chapters/rooted-trees.llms.md#def-tree-leaf)) are the constants and variables and whose internal vertices ([Definition: Internal vertex](../chapters/rooted-trees.llms.md#def-internal-vertex)) are the operations, each with two children. The *internal nodes* of [Definition 1](#def-parse-tree) are these internal vertices: the two names mean the same. It is also called an *expression tree*. The [traversals](../chapters/tree-traversals.llms.md#sec-traversals) turn it back into a string of symbols, in three different ways.

> **NOTE:**
>
> **Definition 2 (Prefix form (Polish notation))** The **prefix form**, or **Polish notation** ([Wikipedia contributors 2026b](#ref-wikipedia_polish_notation)), of an expression whose operations each have two operands is the preorder ([Definition: Preorder](../chapters/tree-traversals.llms.md#def-preorder)) of its parse tree ([Definition 1](#def-parse-tree)). Each operation comes before its two operands.

> **NOTE:**
>
> **Example 3 (A prefix form)** The prefix form ([Definition 2](#def-prefix-form)) of $(7 - 2) \times (3 + 4 \times 2)$, the preorder of the tree of [Figure 2](#fig-expression), is
>
> $$\times \; - \; 7 \; 2 \; + \; 3 \; \times \; 4 \; 2.$$
>
> The first $\times$ applies to the two operands that follow it, $- \; 7 \; 2$ and $+ \; 3 \; \times \; 4 \; 2$, and the $+$ applies to $3$ and $\times \; 4 \; 2$.

> **NOTE:**
>
> **Definition 3 (Postfix form (reverse Polish notation))** The **postfix form**, or **reverse Polish notation** ([Wikipedia contributors 2026c](#ref-wikipedia_reverse_polish_notation)), of an expression whose operations each have two operands is the postorder ([Definition: Postorder](../chapters/tree-traversals.llms.md#def-postorder)) of its parse tree ([Definition 1](#def-parse-tree)). Each operation comes after its two operands.

> **NOTE:**
>
> **Example 4 (A postfix form)** The postfix form ([Definition 3](#def-postfix-form)) of $(7 - 2) \times (3 + 4 \times 2)$, the postorder of the tree of [Figure 2](#fig-expression), is
>
> $$7 \; 2 \; - \; 3 \; 4 \; 2 \; \times \; + \; \times.$$

> **NOTE:**
>
> *Remark 3* (Inorder needs parentheses). The inorder ([Definition: Inorder](../chapters/tree-traversals.llms.md#def-inorder)) of the tree of [Figure 2](#fig-expression) is
>
> $$7 - 2 \times 3 + 4 \times 2,$$
>
> the symbols of the expression in their order, without the parentheses. With the usual precedence ([Remark 1](#rem-expression-parse-tree)), this string groups as $(7 - (2 \times 3)) + (4 \times 2)$, whose parse tree has $+$ at its root and whose value is 9, not 55. So the inorder needs parentheses to give back the expression, for example a pair around each operation: $((7 - 2) \times (3 + (4 \times 2)))$. The prefix form ([Definition 2](#def-prefix-form)) and the postfix form ([Definition 3](#def-postfix-form)) need no parentheses, since each operation has exactly two operands.

> **NOTE:**
>
> **Definition 4 (Stack)** A **stack** ([Wikipedia contributors 2026d](#ref-wikipedia_stack_abstract_data_type)) is a list that a program changes in only two ways: it adds an element at the front of the list, which is called *pushing* the element, and it removes the element at the front, which is called *popping* it. So the last element pushed is the first one popped, as with a stack of plates. A queue ([Definition: Queue](../chapters/graph-search.llms.md#def-queue)), in contrast, adds at the back.

> **NOTE:**
>
> **Example 5 (Computing a postfix form with a stack)** To compute the value of a postfix form ([Definition 3](#def-postfix-form)), read it from left to right with a stack ([Definition 4](#def-stack)) that starts empty:
>
> - push each number;
> - for each operation, pop a number $b$, then pop a number $a$, and push the result of $a$ and $b$ under that operation.
>
> At the end the stack holds only the value. For $7 \; 2 \; - \; 3 \; 4 \; 2 \; \times \; + \; \times$ ([Example 4](#exm-postfix-form)), with the front of the stack written first:
>
> |   Read   | Stack after it                    |
> |:--------:|:----------------------------------|
> |   $7$    | $7$                               |
> |   $2$    | $2, 7$                            |
> |   $-$    | $5$, since $7 - 2 = 5$            |
> |   $3$    | $3, 5$                            |
> |   $4$    | $4, 3, 5$                         |
> |   $2$    | $2, 4, 3, 5$                      |
> | $\times$ | $8, 3, 5$, since $4 \times 2 = 8$ |
> |   $+$    | $11, 5$, since $3 + 8 = 11$       |
> | $\times$ | $55$, since $5 \times 11 = 55$    |
>
> The value is 55, as in [Solution 1](#sol-last-operation).

> **NOTE:**
>
> **Example 6 (Evaluating a parse tree in Racket)** In Racket, store a parse tree ([Definition 1](#def-parse-tree)) as a number for a leaf, and as a list `(op a b)` for an operation `op` with operands `a` and `b`. The tree of [Figure 2](#fig-expression) is `'(* (- 7 2) (+ 3 (* 4 2)))`. These functions compute its value, working from the leaves up:
>
> ``` racket
> (define (apply-op op a b)
>   (cond [(eq? op '+) (+ a b)]
>         [(eq? op '-) (- a b)]
>         [(eq? op '*) (* a b)]
>         [(eq? op '/) (/ a b)]))
>
> (define (evaluate e)
>   (if (number? e)
>       e
>       (apply-op (first e) (evaluate (second e)) (evaluate (third e)))))
> ```
>
> - `(cond [test value] ...)` returns the `value` of the first clause whose `test` is true.
> - `(eq? x y)` is true when `x` and `y` are the same symbol.
> - `(number? e)` is true when `e` is a number.
>
> `evaluate` computes the value of the tree. Without the quote, `(* (- 7 2) (+ 3 (* 4 2)))` is itself Racket code, and it has the same value, because Racket writes each arithmetic operation in [prefix form](#def-prefix-form), with a pair of parentheses around each operation:
>
> ``` racket
> (evaluate '(* (- 7 2) (+ 3 (* 4 2))))
> ; 55
> (* (- 7 2) (+ 3 (* 4 2)))
> ; 55
> ```

> **NOTE:**
>
> **Example 7 (A postfix calculator in Racket)** The method of [Example 5](#exm-postfix-stack) uses a list as the stack ([Definition 4](#def-stack)): `cons` pushes, and `first` and `rest` pop. With `apply-op` from [Example 6](#exm-racket-evaluate),
>
> ``` racket
> (define (postfix-loop symbols stack)
>   (cond [(empty? symbols) (first stack)]
>         [(number? (first symbols))
>          (postfix-loop (rest symbols) (cons (first symbols) stack))]
>         [else
>          (postfix-loop (rest symbols)
>                        (cons (apply-op (first symbols)
>                                        (second stack)
>                                        (first stack))
>                              (rest (rest stack))))]))
>
> (define (evaluate-postfix symbols)
>   (postfix-loop symbols empty))
> ```
>
> In the last clause, `(first stack)` is the number $b$ popped first and `(second stack)` is the number $a$ under it. The postfix form of the tree of [Figure 2](#fig-expression) has the same value as the tree:
>
> ``` racket
> (evaluate-postfix '(7 2 - 3 4 2 * + *))
> ; 55
> ```

# Definitions on this page

- [Definition 1 (Parse tree)](#def-parse-tree)
- [Definition 2 (Prefix form (Polish notation))](#def-prefix-form)
- [Definition 3 (Postfix form (reverse Polish notation))](#def-postfix-form)
- [Definition 4 (Stack)](#def-stack)

# References

Wikipedia contributors. 2026a. *Parse Tree — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Parse_tree>.

Wikipedia contributors. 2026b. *Polish Notation — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Polish_notation>.

Wikipedia contributors. 2026c. *Reverse Polish Notation — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Reverse_Polish_notation>.

Wikipedia contributors. 2026d. *Stack (Abstract Data Type) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Stack_(abstract_data_type)>.

Back to top
