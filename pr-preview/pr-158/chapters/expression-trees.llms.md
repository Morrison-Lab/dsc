# Expression Trees

Code

Expression trees, and the infix, prefix and postfix forms of an expression

Published

Last modified: 2026-12-31 09:57:31 (PST)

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
> **Example 1 (The expression tree of** $(7 - 2) \times (3 + 4 \times 2)$) The [expression tree](#def-expression-tree) of $(7 - 2) \times (3 + 4 \times 2)$ is the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree)
>
> $$\operatorname{node}\mathopen{}\left(\times, \operatorname{node}\mathopen{}\left(-, \operatorname{single}(7), \operatorname{single}(2)\right)\mathclose{}, \operatorname{node}\mathopen{}\left(+, \operatorname{single}(3), \operatorname{node}\mathopen{}\left(\times, \operatorname{single}(4), \operatorname{single}(2)\right)\mathclose{}\right)\mathclose{}\right)\mathclose{},$$
>
> with $\operatorname{single}$ as in [Remark: Writing a binary tree with one vertex](../chapters/binary-trees.llms.md#rem-single), drawn in [Figure 1](#fig-expression). Its root is the last operation, found in [Solution 1](#sol-last-operation), its leaves ([Definition: Leaf](../chapters/rooted-trees.llms.md#def-tree-leaf)) are the numbers, and each internal vertex ([Definition: Internal vertex](../chapters/rooted-trees.llms.md#def-internal-vertex)) is an operation with its two operands as its subtrees. Two vertices have the label 2, and two have the label $\times$.
>
> [![A binary tree with root labeled times. Below the root to the left is minus, whose left and right children are 7 and 2. Below the root to the right is plus, whose left child is 3 and whose right child is times, whose children are 4 and 2.](../images/trees-expression.png)](../images/trees-expression.png "Figure 1: The expression tree of (7 - 2) \times (3 + 4 \times 2).")
>
> Figure 1: The [expression tree](#def-expression-tree) of $(7 - 2) \times (3 + 4 \times 2)$.

> **NOTE:**
>
> *Remark 1* (Expression trees are binary trees). An [expression tree](#def-expression-tree) is a [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) whose [leaves](../chapters/rooted-trees.llms.md#def-tree-leaf) are the constants and variables and whose [internal vertices](../chapters/rooted-trees.llms.md#def-internal-vertex) are the operations, each with two [children](../chapters/rooted-trees.llms.md#def-tree-child). The *internal nodes* of [Definition 3 in Expressions and Algorithms (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree) are these internal vertices: the two names mean the same. The [traversals](../chapters/tree-traversals.llms.md#sec-traversals) turn an expression tree back into a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of symbols, in three different ways.

# 2 Prefix and postfix forms

> **NOTE:**
>
> **Definition 2 (Prefix form (Polish notation))** The **prefix form**, or **Polish notation** [\[2\]](#ref-wikipedia_polish_notation), of an expression whose operations each have two operands is the preorder ([Definition: Preorder](../chapters/tree-traversals.llms.md#def-preorder)) of its parse tree ([Definition 3 in Expressions and Algorithms (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree)). Each operation comes before its two operands.

> **NOTE:**
>
> **Example 2 (A prefix form)** The prefix form ([Definition 2](#def-prefix-form)) of $(7 - 2) \times (3 + 4 \times 2)$, the preorder of the tree of [Figure 1](#fig-expression), is
>
> $$\times \; - \; 7 \; 2 \; + \; 3 \; \times \; 4 \; 2.$$
>
> The first $\times$ applies to the two operands that follow it, $- \; 7 \; 2$ and $+ \; 3 \; \times \; 4 \; 2$, and the $+$ applies to $3$ and $\times \; 4 \; 2$.

> **NOTE:**
>
> **Definition 3 (Postfix form (reverse Polish notation))** The **postfix form**, or **reverse Polish notation** [\[3\]](#ref-wikipedia_reverse_polish_notation), of an expression whose operations each have two operands is the postorder ([Definition: Postorder](../chapters/tree-traversals.llms.md#def-postorder)) of its parse tree ([Definition 3 in Expressions and Algorithms (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree)). Each operation comes after its two operands.

> **NOTE:**
>
> **Example 3 (A postfix form)** The postfix form ([Definition 3](#def-postfix-form)) of $(7 - 2) \times (3 + 4 \times 2)$, the postorder of the tree of [Figure 1](#fig-expression), is
>
> $$7 \; 2 \; - \; 3 \; 4 \; 2 \; \times \; + \; \times.$$

> **NOTE:**
>
> *Remark 2* (Inorder needs parentheses). The inorder ([Definition: Inorder](../chapters/tree-traversals.llms.md#def-inorder)) of the tree of [Figure 1](#fig-expression) is
>
> $$7 - 2 \times 3 + 4 \times 2,$$
>
> the symbols of the expression in their order, without the parentheses. With the usual precedence ([Remark 1 in Expressions and Algorithms (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#rem-expression-parse-tree)), this string groups as $(7 - (2 \times 3)) + (4 \times 2)$, whose parse tree has $+$ at its root and whose value is 9, not 55. So the inorder needs parentheses to give back the expression, for example a pair around each operation: $((7 - 2) \times (3 + (4 \times 2)))$. The prefix form ([Definition 2](#def-prefix-form)) and the postfix form ([Definition 3](#def-postfix-form)) need no parentheses, since each operation has exactly two operands.

# 3 Evaluating an expression

> **NOTE:**
>
> **Definition 4 (Stack)** A **[stack](https://en.wiktionary.org/wiki/stack)** [\[4\]](#ref-wikipedia_stack_abstract_data_type) is a list that a program changes in only two ways: it adds an element at the front of the list, which is called *pushing* the element, and it removes the element at the front, which is called *popping* it. So the last element pushed is the first one popped, as with a stack of plates. A queue ([Definition: Queue](../chapters/graph-search.llms.md#def-queue)), in contrast, adds at the back.

> **NOTE:**
>
> **Example 4 (Computing a postfix form with a stack)** To compute the value of a postfix form ([Definition 3](#def-postfix-form)), read it from left to right with a stack ([Definition 4](#def-stack)) that starts empty:
>
> - push each number;
> - for each operation, pop a number $b$, then pop a number $a$, and push the result of $a$ and $b$ under that operation.
>
> At the end the stack holds only the value. For $7 \; 2 \; - \; 3 \; 4 \; 2 \; \times \; + \; \times$ ([Example 3](#exm-postfix-form)), with the front of the stack written first:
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
> **Example 5 (Evaluating a parse tree in Racket)** In Racket, store a parse tree ([Definition 3 in Expressions and Algorithms (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-parse-tree)) as a number for a leaf, and as a list `(op a b)` for an operation `op` with operands `a` and `b`. The tree of [Figure 1](#fig-expression) is `'(* (- 7 2) (+ 3 (* 4 2)))`. These functions compute its value, working from the leaves up:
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
> **Example 6 (A postfix calculator in Racket)** The method of [Example 4](#exm-postfix-stack) uses a list as the stack ([Definition 4](#def-stack)): `cons` pushes, and `first` and `rest` pop. With `apply-op` from [Example 5](#exm-racket-evaluate),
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
> In the last clause, `(first stack)` is the number $b$ popped first and `(second stack)` is the number $a$ under it. The postfix form of the tree of [Figure 1](#fig-expression) has the same value as the tree:
>
> ``` racket
> (evaluate-postfix '(7 2 - 3 4 2 * + *))
> ; 55
> ```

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
