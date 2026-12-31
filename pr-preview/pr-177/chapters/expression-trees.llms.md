# Expression Trees

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Expression trees, and the infix, prefix and postfix forms of an expression

Published

Last modified: 2026-12-31 15:20:57 (PST)

> **NOTE:**
>
> [Expression trees](#def-expression-tree), and the infix, prefix (Polish) and postfix (reverse Polish) forms of an expression, with parentheses needed only in the infix form, come from Kameron Decker Harris’s Fall 2026 lecture notes on trees. The examples, the exercises and the Racket functions are new.

# 1 Expression trees

> **NOTE:**
>
> **Exercise 1 (The last operation)** To compute $(7 - 2) \times (3 + 4 \times 2)$ by hand, which operation do you carry out last?

> **NOTE:**
>
> *Solution 1*. The multiplication between the two parenthesized parts. Both parts have to be computed before it: $7 - 2 = 5$, and, since multiplication comes before addition, $3 + 4 \times 2 = 3 + 8 = 11$. Then $5 \times 11 = 55$.

> **NOTE:**
>
> **Definition 1 (Expression tree, binary expression tree)**  
>
> An **expression tree** (also called a **binary expression tree**) is a [parse tree](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree) in which every operation has two operands [\[1\]](#ref-wikipedia_binary_expression_tree).

> **NOTE:**
>
> **Example 1 (An expression with four operations)** With $\operatorname{single}$ as in [Remark: Writing a binary tree with one vertex](../chapters/binary-trees.llms.md#rem-single), the [expression tree](#def-expression-tree) $E$ of $(7 - 2) \times (3 + 4 \times 2)$ is the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) with these parts:
>
> $$\begin{aligned}E_1 &= {\operatorname{node}\mathopen{}\left(-, {\operatorname{single}\mathopen{}\left(7\right)\mathclose{}}, {\operatorname{single}\mathopen{}\left(2\right)\mathclose{}}\right)\mathclose{}},
> \\ E_2 &= {\operatorname{node}\mathopen{}\left(+, {\operatorname{single}\mathopen{}\left(3\right)\mathclose{}}, {\operatorname{node}\mathopen{}\left(\times, {\operatorname{single}\mathopen{}\left(4\right)\mathclose{}}, {\operatorname{single}\mathopen{}\left(2\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}},
> \\ E &= {\operatorname{node}\mathopen{}\left(\times, E_1, E_2\right)\mathclose{}}.
> \end{aligned}
> \tag{1}$$
>
> $E_1$ is the expression tree of $7 - 2$, and $E_2$ is the expression tree of $3 + 4 \times 2$.

> **NOTE:**
>
> **Example 2 (Drawing an expression tree)**  
>
> [![A binary tree with root labeled times. Below the root to the left is minus, whose left and right children are 7 and 2. Below the root to the right is plus, whose left child is 3 and whose right child is times, whose children are 4 and 2.](../images/trees-expression.svg)](../images/trees-expression.svg "Figure 1: The expression tree E of (7 - 2) \times (3 + 4 \times 2).")
>
> Figure 1: The [expression tree](#def-expression-tree) $E$ of $(7 - 2) \times (3 + 4 \times 2)$.
>
> The root is the last operation, found in [Solution 1](#sol-last-operation). The [leaves](../chapters/rooted-trees.llms.md#def-tree-leaf) are the numbers. Each [internal vertex](../chapters/rooted-trees.llms.md#def-internal-vertex) is an operation, with its two operands as its [subtrees](../chapters/binary-trees.llms.md#def-binary-tree). Two vertices have the label 2, and two have the label $\times$.

> **NOTE:**
>
> *Remark 1* (Expression trees are binary trees). An [expression tree](#def-expression-tree) is a [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) whose [leaves](../chapters/rooted-trees.llms.md#def-tree-leaf) are the constants and variables and whose [internal vertices](../chapters/rooted-trees.llms.md#def-internal-vertex) are the operations, each with two [children](../chapters/rooted-trees.llms.md#def-tree-child). The *internal nodes* of [Definition 3 in Expressions and Algorithms (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree) are these internal vertices: the two names mean the same. The [traversals](../chapters/tree-traversals.llms.md#sec-traversals) turn an expression tree back into a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of symbols, in three different ways.

# 2 Prefix and postfix forms

> **NOTE:**
>
> **Definition 2 (Prefix form (Polish notation))** The **prefix form**, or **Polish notation** [\[2\]](#ref-wikipedia_polish_notation), of an expression whose operations each have two operands is the preorder ([Definition: Preorder](../chapters/tree-traversals.llms.md#def-preorder)) of its parse tree ([Definition 3 in Expressions and Algorithms (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree)). Each operation comes before its two operands.

> **NOTE:**
>
> **Example 3 (A prefix form)** The prefix form ([Definition 2](#def-prefix-form)) of $(7 - 2) \times (3 + 4 \times 2)$, the preorder of the tree of [Figure 1](#fig-expression), is
>
> $$\times \; - \; 7 \; 2 \; + \; 3 \; \times \; 4 \; 2.$$
>
> The first $\times$ applies to the two operands that follow it, $- \; 7 \; 2$ and $+ \; 3 \; \times \; 4 \; 2$, and the $+$ applies to $3$ and $\times \; 4 \; 2$.

> **NOTE:**
>
> **Definition 3 (Postfix form (reverse Polish notation))** The **postfix form**, or **reverse Polish notation** [\[3\]](#ref-wikipedia_reverse_polish_notation), of an expression whose operations each have two operands is the postorder ([Definition: Postorder](../chapters/tree-traversals.llms.md#def-postorder)) of its parse tree ([Definition 3 in Expressions and Algorithms (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree)). Each operation comes after its two operands.

> **NOTE:**
>
> **Example 4 (A postfix form)** The postfix form ([Definition 3](#def-postfix-form)) of $(7 - 2) \times (3 + 4 \times 2)$, the postorder of the tree of [Figure 1](#fig-expression), is
>
> $$7 \; 2 \; - \; 3 \; 4 \; 2 \; \times \; + \; \times.$$

> **NOTE:**
>
> **Example 5 (Inorder loses the parentheses)** The [inorder](../chapters/tree-traversals.llms.md#def-inorder) of the [expression tree](#def-expression-tree) of $(7 - 2) \times (3 + 4 \times 2)$ in [Figure 1](#fig-expression) is
>
> $$7 - 2 \times 3 + 4 \times 2,
> \tag{2}$$
>
> the symbols of the expression in their order, without the parentheses. With [the usual precedence](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#rem-expression-parse-tree), this [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) groups as $(7 - (2 \times 3)) + (4 \times 2)$. The root of its [parse tree](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree) is $+$, and its value is 9, not 55.
>
> Adding parentheses around each operation gives $((7 - 2) \times (3 + (4 \times 2)))$, whose value is 55.

> **NOTE:**
>
> *Remark 2* (Inorder needs parentheses). The [inorder](../chapters/tree-traversals.llms.md#def-inorder) of an [expression tree](#def-expression-tree) needs parentheses to give back the expression. Parentheses around each operation are enough.
>
> The [prefix form](#def-prefix-form) and the [postfix form](#def-postfix-form) need no parentheses, since each operation has exactly two operands.

# 3 Evaluating an expression

> **NOTE:**
>
> **Definition 4 (Stack)** A **[stack](https://en.wiktionary.org/wiki/stack)** [\[4\]](#ref-wikipedia_stack_abstract_data_type) is a list that a program changes in only two ways: it adds an element at the front of the list, which is called *pushing* the element, and it removes the element at the front, which is called *popping* it. So the last element pushed is the first one popped, as with a stack of plates. A queue ([Definition: Queue](../chapters/graph-search.llms.md#def-queue)), in contrast, adds at the back.

> **NOTE:**
>
> *Remark 3* (Computing a postfix form with a stack). To compute the value of a [postfix form](#def-postfix-form), start with an empty [stack](#def-stack), and read the symbols from left to right:
>
> - push each number;
> - for each operation, pop a number $b$, then pop a number $a$, and push the result of the operation on $a$ and $b$, in this order.
>
> At the end, the stack holds only the value.

> **NOTE:**
>
> **Example 6 (The first six symbols of a postfix form)** [Example 4](#exm-postfix-form) gives the [postfix form](#def-postfix-form) of $(7 - 2) \times (3 + 4 \times 2)$:
>
> $$7 \; 2 \; - \; 3 \; 4 \; 2 \; \times \; + \; \times.
> \tag{3}$$
>
> [Table 1](#tbl-postfix-stack) follows the method of [Remark 3](#rem-postfix-stack) on its first six symbols, with the front of the [stack](#def-stack) written first. The $-$ pops 2, then pops 7, and pushes $7 - 2 = 5$.
>
> | Read                | $7$ |  $2$   | $-$ |  $3$   |    $4$    |     $2$      |
> |:--------------------|:---:|:------:|:---:|:------:|:---------:|:------------:|
> | [Stack](#def-stack) | $7$ | $2, 7$ | $5$ | $3, 5$ | $4, 3, 5$ | $2, 4, 3, 5$ |
>
> Table 1: The [stack](#def-stack) after each of the first six symbols.

> **NOTE:**
>
> **Example 7 (The last three symbols of a postfix form)** After the first six symbols of $7 \; 2 \; - \; 3 \; 4 \; 2 \; \times \; + \; \times$, the [stack](#def-stack) is $2, 4, 3, 5$ ([Table 1](#tbl-postfix-stack)).
>
> 1.  The first $\times$ pops 2 and 4, and pushes $4 \times 2 = 8$. The stack is $8, 3, 5$.
> 2.  The $+$ pops 8 and 3, and pushes $3 + 8 = 11$. The stack is $11, 5$.
> 3.  The last $\times$ pops 11 and 5, and pushes $5 \times 11 = 55$.
>
> The value of the [postfix form](#def-postfix-form) is 55, as in [Solution 1](#sol-last-operation).

> **NOTE:**
>
> **Example 8 (A parse tree in Racket)** In Racket, store a [parse tree](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree) as a number for a [leaf](../chapters/rooted-trees.llms.md#def-tree-leaf), and as a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `(op a b)` for an operation `op` with operands `a` and `b`. The tree of [Figure 1](#fig-expression) is `'(* (- 7 2) (+ 3 (* 4 2)))`.
>
> Without the quote, this list is itself Racket code, because Racket writes each arithmetic operation in [prefix form](#def-prefix-form), with parentheses around each operation:
>
> Show code
>
> ``` racket
> (* (- 7 2) (+ 3 (* 4 2)))
> ; 55
> ```

> **NOTE:**
>
> **Example 9 (Choosing between cases in Racket)** `(cond [test value] ...)` returns the `value` of the first clause whose `test` is true. A last clause `[else value]` handles every other case.
>
> Show code
>
> ``` racket
> (define (sign-name n)
>   (cond [(< n 0) 'negative]
>         [(= n 0) 'zero]
>         [else 'positive]))
>
> (sign-name -3)
> ; 'negative
> (sign-name 4)
> ; 'positive
> ```

> **NOTE:**
>
> **Example 10 (Applying one operation in Racket)** `(apply-op op a b)` returns the result of the operation named by the symbol `op` on the numbers `a` and `b`:
>
> Show code
>
> ``` racket
> (define (apply-op op a b)
>   (cond [(eq? op '+) (+ a b)]
>         [(eq? op '-) (- a b)]
>         [(eq? op '*) (* a b)]
>         [(eq? op '/) (/ a b)]))
>
> (apply-op '- 7 2)
> ; 5
> ```
>
> `cond` is explained in [Example 9](#exm-racket-cond), and `(eq? x y)` is true when `x` and `y` are the same symbol.

> **NOTE:**
>
> **Example 11 (Evaluating a parse tree in Racket)** `evaluate` computes the value of a [parse tree](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree) `e` stored as in [Example 8](#exm-racket-expression), from the [leaves](../chapters/rooted-trees.llms.md#def-tree-leaf) up. It uses `apply-op` of [Example 10](#exm-racket-apply-op), and `(number? e)`, which is true when `e` is a number.
>
> Show code
>
> ``` racket
> (define (evaluate e)
>   (if (number? e)
>       e
>       (apply-op (first e)
>                 (evaluate (second e))
>                 (evaluate (third e)))))
>
> (evaluate '(* (- 7 2) (+ 3 (* 4 2))))
> ; 55
> ```
>
> The value is that of the same [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) without the quote.

> **NOTE:**
>
> **Example 12 (One step of a postfix calculator in Racket)** `postfix-loop` returns the value of the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `symbols`, by the method of [Remark 3](#rem-postfix-stack) with the list `stack` as the [stack](#def-stack). [`apply-op`](#exm-racket-apply-op) gets the number popped second, then the number popped first.
>
> Show code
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
> ```

> **NOTE:**
>
> **Example 13 (A postfix calculator in Racket)** `evaluate-postfix` starts `postfix-loop` of [Example 12](#exm-racket-postfix-loop) with an empty [stack](#def-stack):
>
> Show code
>
> ``` racket
> (define (evaluate-postfix symbols)
>   (postfix-loop symbols empty))
>
> (evaluate-postfix '(7 2 - 3 4 2 * + *))
> ; 55
> ```
>
> The [postfix form](#def-postfix-form) of the [tree](#def-expression-tree) of [Figure 1](#fig-expression) has the same value as the tree ([Example 11](#exm-racket-evaluate)).

# Definitions on this page

- [Definition 1 (Expression tree, binary expression tree)](#def-expression-tree)
- [Definition 2 (Prefix form (Polish notation))](#def-prefix-form)
- [Definition 3 (Postfix form (reverse Polish notation))](#def-postfix-form)
- [Definition 4 (Stack)](#def-stack)

# References

\[1\]

Wikipedia contributors, “Binary expression tree — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Binary_expression_tree>

\[2\]

Wikipedia contributors, “Polish notation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Polish_notation>

\[3\]

Wikipedia contributors, “Reverse Polish notation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Reverse_Polish_notation>

\[4\]

Wikipedia contributors, “Stack (abstract data type) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Stack_(abstract_data_type)>

Back to top
