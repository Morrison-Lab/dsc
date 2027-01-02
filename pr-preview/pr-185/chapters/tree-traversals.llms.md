# Tree Traversals

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Preorder, inorder, postorder and level order, and binary trees in Racket

Published

Last modified: 2027-01-02 00:19:24 (PST)

> **NOTE:**
>
> Preorder, inorder and postorder traversal come from Kameron Decker Harris’s Fall 2026 lecture notes on trees. The notes define the traversals for ordered rooted trees, by pseudocode; here they are defined recursively for binary trees, as lists, and a remark extends preorder and postorder to ordered rooted trees. Level order, as breadth-first search from the root, follows the course calendar’s “tree traversal”. The proofs, the examples, the exercises and the Racket functions are new.

# 1 Preorder, inorder and postorder

> **NOTE:**
>
> **Exercise 1 (Root first)** List the labels of the binary tree $B$ of [Figure](../chapters/binary-trees.llms.md#fig-binary) by this rule: list the root, then list the left subtree by the same rule, then list the right subtree by the same rule. What list do you get?

> **NOTE:**
>
> *Solution 1*.
>
> $m, f, c, h, j, t, r, p, w$. The root $m$ comes first. Next comes the left subtree, rooted at $f$: first $f$, then its left subtree, $c$, then its right subtree, $h$ followed by $j$. Last comes the right subtree, rooted at $t$: first $t$, then $r$ followed by $p$, then $w$. [Figure 1](#fig-preorder) numbers each vertex by its place in this list.
>
> [![The binary tree B, with a black numbered disc beside each vertex giving its place in preorder. m is 1, f is 2, c is 3, h is 4, j is 5, t is 6, r is 7, p is 8, and w is 9. The left subtree of m, holding f, c, h, and j, takes the numbers 2 to 5, all before the right subtree of m, holding t, r, p, and w, which takes 6 to 9.](../images/trees-preorder.svg)](../images/trees-preorder.svg "Figure 1: The binary tree B, with each vertex numbered by its place in preorder.")
>
> Figure 1: The [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $B$, with each vertex numbered by its place in [preorder](#def-preorder).

> **NOTE:**
>
> **Definition 1 (Preorder)** The **preorder** of a [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $T$ is the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of the labels of its vertices with the root first, then the preorder of its left [subtree](../chapters/rooted-trees.llms.md#def-subtree), then the preorder of its right subtree [\[1\]](#ref-wiktionary_preorder), [\[2\]](#ref-wikipedia_tree_traversal). In symbols, the preorder ${\operatorname{preorder}\mathopen{}\left(T\right)\mathclose{}}$ is defined recursively, following the recursive definition of binary trees:
>
> $$\begin{aligned}
> {\operatorname{preorder}\mathopen{}\left(\mathtt{nil}\right)\mathclose{}} &\stackrel{\text{def}}{=}\mathtt{empty},
> \\ {\operatorname{preorder}\mathopen{}\left({\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}\right)\mathclose{}} &\stackrel{\text{def}}{=}{\operatorname{cons}\mathopen{}\left(x, {\operatorname{app}\mathopen{}\left({\operatorname{preorder}\mathopen{}\left(L\right)\mathclose{}}, {\operatorname{preorder}\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}},
> \end{aligned}
> \tag{1}$$
>
> where $\operatorname{app}$ is the [append](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-append).

> **NOTE:**
>
> **Example 1 (Preorder of a one-vertex tree)** The [preorder](#def-preorder) of the one-vertex [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) ${\operatorname{single}\mathopen{}\left(p\right)\mathclose{}}$ is a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) with one entry:
>
> $$\begin{aligned}
> {\operatorname{preorder}\mathopen{}\left({\operatorname{single}\mathopen{}\left(p\right)\mathclose{}}\right)\mathclose{}}
> &= {\operatorname{cons}\mathopen{}\left(p, {\operatorname{app}\mathopen{}\left(\mathtt{empty}, \mathtt{empty}\right)\mathclose{}}\right)\mathclose{}}
> && \text{(both subtrees are empty)}
> \\&= {\operatorname{cons}\mathopen{}\left(p, \mathtt{empty}\right)\mathclose{}}
> && \text{(append two empty lists)}
> \end{aligned}
> \tag{2}$$

> **NOTE:**
>
> **Example 2 (Preorder of a two-vertex tree)** Let $B$ be the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) of [Example: A binary tree with nine vertices](../chapters/binary-trees.llms.md#exm-binary-tree). Its [subtree](../chapters/rooted-trees.llms.md#def-subtree) with root $r$ is ${\operatorname{node}\mathopen{}\left(r, {\operatorname{single}\mathopen{}\left(p\right)\mathclose{}}, \mathtt{nil}\right)\mathclose{}}$. [Example 1](#exm-preorder-single) gives the [preorder](#def-preorder) of the left subtree. Use it in the preorder of the whole subtree:
>
> $$\begin{aligned}
> & {\operatorname{preorder}\mathopen{}\left({\operatorname{node}\mathopen{}\left(r, {\operatorname{single}\mathopen{}\left(p\right)\mathclose{}}, \mathtt{nil}\right)\mathclose{}}\right)\mathclose{}}
> \\&= {\operatorname{cons}\mathopen{}\left(r, {\operatorname{app}\mathopen{}\left({\operatorname{cons}\mathopen{}\left(p, \mathtt{empty}\right)\mathclose{}}, \mathtt{empty}\right)\mathclose{}}\right)\mathclose{}}
> && \text{(preorder of each subtree)}
> \\&= {\operatorname{cons}\mathopen{}\left(r, {\operatorname{cons}\mathopen{}\left(p, \mathtt{empty}\right)\mathclose{}}\right)\mathclose{}}
> && \text{(append the empty list)}
> \end{aligned}
> \tag{3}$$
>
> The result is the list $r, p$. In the same way, ${\operatorname{preorder}\mathopen{}\left(B\right)\mathclose{}}$ is the list of [Solution 1](#sol-root-first), and [Figure 1](#fig-preorder) numbers the vertices in that order.

> **NOTE:**
>
> **Definition 2 (Inorder)** The **inorder** of a [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $T$ is the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of the labels of its vertices with the inorder of its left [subtree](../chapters/rooted-trees.llms.md#def-subtree) first, then the root, then the inorder of its right subtree [\[2\]](#ref-wikipedia_tree_traversal), [\[3\]](#ref-wiktionary_inorder). In symbols, the inorder ${\operatorname{inorder}\mathopen{}\left(T\right)\mathclose{}}$ is defined recursively:
>
> $$\begin{aligned}
> {\operatorname{inorder}\mathopen{}\left(\mathtt{nil}\right)\mathclose{}} &\stackrel{\text{def}}{=}\mathtt{empty},
> \\ {\operatorname{inorder}\mathopen{}\left({\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}\right)\mathclose{}} &\stackrel{\text{def}}{=}{\operatorname{app}\mathopen{}\left({\operatorname{inorder}\mathopen{}\left(L\right)\mathclose{}}, {\operatorname{cons}\mathopen{}\left(x, {\operatorname{inorder}\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}.
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 3 (Inorder of** $B$) The inorder ([Definition 2](#def-inorder)) of the binary tree $B$ of [Example: A binary tree with nine vertices](../chapters/binary-trees.llms.md#exm-binary-tree) is the list
>
> $$c, f, h, j, m, p, r, t, w.$$
>
> It is the inorder of $B_1$, which is $c, f, h, j$, then the root $m$, then the inorder of $B_2$, which is $p, r, t, w$. In [Figure 2](#fig-inorder), the numbers grow from left to right across the drawing.
>
> [![The binary tree B, with a black numbered disc beside each vertex giving its place in inorder. c is 1, f is 2, h is 3, j is 4, m is 5, p is 6, r is 7, t is 8, and w is 9. Read from left to right across the drawing, the numbers go 1 to 9 in order.](../images/trees-inorder.svg)](../images/trees-inorder.svg "Figure 2: The binary tree B, with each vertex numbered by its place in inorder.")
>
> Figure 2: The [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $B$, with each vertex numbered by its place in [inorder](#def-inorder).

> **NOTE:**
>
> *Remark 1* (The inorder of $B$ is alphabetical). The labels of $B$ come out in alphabetical order in its [inorder](#def-inorder) ([Example 3](#exm-inorder)), because $B$ was built so that every label in a left [subtree](../chapters/rooted-trees.llms.md#def-subtree) comes before the label of its root in the alphabet, and every label in a right subtree comes after it.

> **NOTE:**
>
> **Definition 3 (Postorder)** The **postorder** of a [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $T$ is the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of the labels of its vertices with the postorder of its left [subtree](../chapters/rooted-trees.llms.md#def-subtree) first, then the postorder of its right subtree, then the root [\[2\]](#ref-wikipedia_tree_traversal), [\[4\]](#ref-wiktionary_postorder). In symbols, the postorder ${\operatorname{postorder}\mathopen{}\left(T\right)\mathclose{}}$ is defined recursively:
>
> $$\begin{aligned}
> {\operatorname{postorder}\mathopen{}\left(\mathtt{nil}\right)\mathclose{}} &\stackrel{\text{def}}{=}\mathtt{empty},
> \\ {\operatorname{postorder}\mathopen{}\left({\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}\right)\mathclose{}} &\stackrel{\text{def}}{=}{\operatorname{app}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(L\right)\mathclose{}}, {\operatorname{app}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(R\right)\mathclose{}}, {\operatorname{cons}\mathopen{}\left(x, \mathtt{empty}\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}.
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> **Example 4 (Postorder of** $B$) The postorder ([Definition 3](#def-postorder)) of the binary tree $B$ of [Example: A binary tree with nine vertices](../chapters/binary-trees.llms.md#exm-binary-tree) is the list
>
> $$c, j, h, f, p, r, w, t, m.$$
>
> Each vertex comes after all of its descendants ([Definition: Descendant](../chapters/rooted-trees.llms.md#def-descendant)). In [Figure 3](#fig-postorder), each number is larger than the numbers of all the vertex’s descendants.
>
> [![The binary tree B, with a black numbered disc beside each vertex giving its place in postorder. c is 1, j is 2, h is 3, f is 4, p is 5, r is 6, w is 7, t is 8, and m is 9. Each vertex has a larger number than each of its descendants, and the root m has the largest, 9.](../images/trees-postorder.svg)](../images/trees-postorder.svg "Figure 3: The binary tree B, with each vertex numbered by its place in postorder.")
>
> Figure 3: The [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $B$, with each vertex numbered by its place in [postorder](#def-postorder).

> **NOTE:**
>
> *Remark 2* (Postorder visits each subtree before its root). In [postorder](#def-postorder), each vertex comes after all of its [descendants](../chapters/rooted-trees.llms.md#def-descendant) ([Example 4](#exm-postorder)). So postorder is the order to use when the work at a vertex needs the results from its [subtrees](../chapters/rooted-trees.llms.md#def-subtree), such as finding the size of each subtree, or deleting the files in a folder before the folder.

> **NOTE:**
>
> **Exercise 2 (Entries of a preorder)** Let $T$ be a [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) with 9 vertices.
>
> How many entries does the [preorder](#def-preorder) of $T$ have?

> **NOTE:**
>
> *Solution 2*. The [preorder](#def-preorder) has 9 entries. Each step of the recursion puts one label in the list, the label of a root, and each vertex is the root of exactly one [subtree](../chapters/rooted-trees.llms.md#def-subtree). So each vertex gives one entry.

> **NOTE:**
>
> **Theorem 1 (A traversal has one entry for each vertex)** The [preorder](#def-preorder), the [inorder](#def-inorder), and the [postorder](#def-postorder) of a [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $T$ all have the same [length](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list-length), the [size](../chapters/binary-trees.llms.md#def-binary-size) of $T$:
>
> $$\begin{aligned}
> {\operatorname{len}\mathopen{}\left({\operatorname{preorder}\mathopen{}\left(T\right)\mathclose{}}\right)\mathclose{}} &= {\operatorname{size}\mathopen{}\left(T\right)\mathclose{}}
> \\ {\operatorname{len}\mathopen{}\left({\operatorname{inorder}\mathopen{}\left(T\right)\mathclose{}}\right)\mathclose{}} &= {\operatorname{size}\mathopen{}\left(T\right)\mathclose{}}
> \\ {\operatorname{len}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(T\right)\mathclose{}}\right)\mathclose{}} &= {\operatorname{size}\mathopen{}\left(T\right)\mathclose{}}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> *Proof*. We use [structural induction](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-structural-induction) on $T$.
>
> **Base case.** Let $T = \mathtt{nil}$. All three traversals of $T$ are $\mathtt{empty}$, which has length $0 = {\operatorname{size}\mathopen{}\left(\mathtt{nil}\right)\mathclose{}}$.
>
> **Inductive step.** Let $T = {\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$, where $L$ and $R$ are [binary trees](../chapters/binary-trees.llms.md#def-binary-tree). The induction hypothesis is that each of the three traversals of $L$ has ${\operatorname{size}\mathopen{}\left(L\right)\mathclose{}}$ entries, and each of the three traversals of $R$ has ${\operatorname{size}\mathopen{}\left(R\right)\mathclose{}}$ entries.

> **NOTE:**
>
> *Proof* (continued). For the [preorder](#def-preorder):
>
> $$\begin{aligned}
> & {\operatorname{len}\mathopen{}\left({\operatorname{preorder}\mathopen{}\left(T\right)\mathclose{}}\right)\mathclose{}}
> \\&= {\operatorname{len}\mathopen{}\left({\operatorname{cons}\mathopen{}\left(x, {\operatorname{app}\mathopen{}\left({\operatorname{preorder}\mathopen{}\left(L\right)\mathclose{}}, {\operatorname{preorder}\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}
> && \text{(definition of $\operatorname{preorder}$)}
> \\&= 1 + {\operatorname{len}\mathopen{}\left({\operatorname{app}\mathopen{}\left({\operatorname{preorder}\mathopen{}\left(L\right)\mathclose{}}, {\operatorname{preorder}\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}
> && \text{(definition of $\operatorname{len}$)}
> \\&= 1 + {\operatorname{len}\mathopen{}\left({\operatorname{preorder}\mathopen{}\left(L\right)\mathclose{}}\right)\mathclose{}} + {\operatorname{len}\mathopen{}\left({\operatorname{preorder}\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}}
> && \text{(length of an append)}
> \\&= 1 + {\operatorname{size}\mathopen{}\left(L\right)\mathclose{}} + {\operatorname{size}\mathopen{}\left(R\right)\mathclose{}}
> && \text{(induction hypothesis)}
> \end{aligned}
> \tag{7}$$

> **NOTE:**
>
> *Proof* (continued). For the [inorder](#def-inorder):
>
> $$\begin{aligned}
> & {\operatorname{len}\mathopen{}\left({\operatorname{inorder}\mathopen{}\left(T\right)\mathclose{}}\right)\mathclose{}}
> \\&= {\operatorname{len}\mathopen{}\left({\operatorname{app}\mathopen{}\left({\operatorname{inorder}\mathopen{}\left(L\right)\mathclose{}}, {\operatorname{cons}\mathopen{}\left(x, {\operatorname{inorder}\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}
> && \text{(definition of $\operatorname{inorder}$)}
> \\&= {\operatorname{len}\mathopen{}\left({\operatorname{inorder}\mathopen{}\left(L\right)\mathclose{}}\right)\mathclose{}} + {\operatorname{len}\mathopen{}\left({\operatorname{cons}\mathopen{}\left(x, {\operatorname{inorder}\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}
> && \text{(length of an append)}
> \\&= {\operatorname{len}\mathopen{}\left({\operatorname{inorder}\mathopen{}\left(L\right)\mathclose{}}\right)\mathclose{}} + 1 + {\operatorname{len}\mathopen{}\left({\operatorname{inorder}\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}}
> && \text{(definition of $\operatorname{len}$)}
> \\&= {\operatorname{size}\mathopen{}\left(L\right)\mathclose{}} + 1 + {\operatorname{size}\mathopen{}\left(R\right)\mathclose{}}
> && \text{(induction hypothesis)}
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> *Proof* (continued). For the [postorder](#def-postorder):
>
> $$\begin{aligned}
> & {\operatorname{len}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(T\right)\mathclose{}}\right)\mathclose{}}
> \\&= {\operatorname{len}\mathopen{}\left({\operatorname{app}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(L\right)\mathclose{}}, {\operatorname{app}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(R\right)\mathclose{}}, {\operatorname{cons}\mathopen{}\left(x, \mathtt{empty}\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}
> && \text{(definition of $\operatorname{postorder}$)}
> \\&= {\operatorname{len}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(L\right)\mathclose{}}\right)\mathclose{}} + {\operatorname{len}\mathopen{}\left({\operatorname{app}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(R\right)\mathclose{}}, {\operatorname{cons}\mathopen{}\left(x, \mathtt{empty}\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}
> && \text{(length of an append)}
> \\&= {\operatorname{len}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(L\right)\mathclose{}}\right)\mathclose{}} + {\operatorname{len}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}} + {\operatorname{len}\mathopen{}\left({\operatorname{cons}\mathopen{}\left(x, \mathtt{empty}\right)\mathclose{}}\right)\mathclose{}}
> && \text{(length of an append)}
> \\&= {\operatorname{len}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(L\right)\mathclose{}}\right)\mathclose{}} + {\operatorname{len}\mathopen{}\left({\operatorname{postorder}\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}} + 1
> && \text{(definition of $\operatorname{len}$, twice)}
> \\&= {\operatorname{size}\mathopen{}\left(L\right)\mathclose{}} + {\operatorname{size}\mathopen{}\left(R\right)\mathclose{}} + 1
> && \text{(induction hypothesis)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> *Proof* (continued). [Theorem 4 in Recursion (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/recursion.html#thm-append-length) gives the length of an append in all three cases. Each of the three results is ${\operatorname{size}\mathopen{}\left(T\right)\mathclose{}}$, by the definition of [size](../chapters/binary-trees.llms.md#def-binary-size). By structural induction, the three equations hold for every [binary tree](../chapters/binary-trees.llms.md#def-binary-tree).

> **NOTE:**
>
> *Remark 3* (Preorder and postorder of ordered rooted trees). [Preorder](#def-preorder) and [postorder](#def-postorder) make sense for any [ordered rooted tree](../chapters/binary-trees.llms.md#def-ordered-rooted-tree). Let its root $x$ have the [children](../chapters/rooted-trees.llms.md#def-tree-child) $c_1, \ldots, c_k$, in order.
>
> - The preorder is $x$, followed by the preorders of the [subtrees](../chapters/rooted-trees.llms.md#def-subtree) rooted at $c_1, \ldots, c_k$, in turn.
> - The postorder is the postorders of those subtrees, in turn, followed by $x$.

> **NOTE:**
>
> **Example 5 (Preorder and postorder of the phone tree)** In the [ordered rooted tree](../chapters/binary-trees.llms.md#def-ordered-rooted-tree) of [Example: The order of the calls](../chapters/binary-trees.llms.md#exm-ordered-phone), the [children](../chapters/rooted-trees.llms.md#def-tree-child) are, in order:
>
> - $b$, $c$, $d$ for $a$;
> - $e$, $f$ for $b$;
> - $g$ for $d$;
> - $h$ for $g$.
>
> Its [preorder](#def-preorder) is $a, b, e, f, c, d, g, h$. Its [postorder](#def-postorder) is $e, f, b, c, h, g, d, a$.

> **NOTE:**
>
> *Remark 4* (Inorder needs at most two children). [Inorder](#def-inorder) has no standard meaning for an [ordered rooted tree](../chapters/binary-trees.llms.md#def-ordered-rooted-tree) in which a [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) has more than two [children](../chapters/rooted-trees.llms.md#def-tree-child), since there is no single place for the vertex among them.

> **NOTE:**
>
> - The [Binary Tree Traversals](https://opendsa-server.cs.vt.edu/OpenDSA/Books/CS3/html/BinaryTreeTraversal.html) page of the free online textbook OpenDSA animates each [preorder](#def-preorder), [inorder](#def-inorder), and [postorder](#def-postorder) traversal one step at a time [\[5\]](#ref-opendsa2026cs3). Its exercises ask you to click the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the order that a traversal visits them, and they mark each click right or wrong. The code on that page is in Java.

# 2 Level order

> **NOTE:**
>
> **Exercise 3 (Level by level)** List the labels of the binary tree $B$ of [Figure](../chapters/binary-trees.llms.md#fig-binary) level by level ([Definition: Level](../chapters/rooted-trees.llms.md#def-tree-level)): first the vertices at level 0, then those at level 1, and so on, each level from left to right as drawn. What list do you get?

> **NOTE:**
>
> *Solution 3*.
>
> $m, f, t, c, h, r, w, j, p$. Level 0 holds $m$; level 1 holds $f$ and $t$; level 2 holds $c$, $h$, $r$ and $w$; and level 3 holds $j$ and $p$.
>
> [Figure 4](#fig-level-order) shades the levels and numbers each vertex by its place in this list.
>
> [![The binary tree B drawn on four shaded horizontal bands, labeled level 0 to level 3, with a black numbered disc beside each vertex giving its place in level order. Level 0 holds m, numbered 1. Level 1 holds f, numbered 2, and t, numbered 3. Level 2 holds c, h, r, and w, numbered 4 to 7. Level 3 holds j, numbered 8, and p, numbered 9. Every number in a band is smaller than every number in the band below it.](../images/trees-level-bands.svg)](../images/trees-level-bands.svg "Figure 4: The binary tree B with its levels shaded, and each vertex numbered by its place in level order.")
>
> Figure 4: The [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $B$ with its [levels](../chapters/rooted-trees.llms.md#def-tree-level) shaded, and each vertex numbered by its place in [level order](#def-level-order).

> **NOTE:**
>
> **Definition 4 (Level order)** Let $B$ be a binary tree ([Definition: Binary tree](../chapters/binary-trees.llms.md#def-binary-tree)) that is not empty, and let $T$ be its drawing ([Remark: A binary tree as a rooted tree](../chapters/binary-trees.llms.md#rem-binary-drawing)), with root $r$. Give $T$ the adjacency list ([Definition: Adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list)) in which the list of each vertex $v$ is its parent ([Definition: Parent](../chapters/rooted-trees.llms.md#def-tree-parent)), if $v$ has one, then the root of its left subtree and the root of its right subtree, if these subtrees are not empty. The **[level order](https://en.wikipedia.org/wiki/Level_order)** of $B$ [\[2\]](#ref-wikipedia_tree_traversal) is the order in which `bfs(T, r)` ([Definition: Breadth-first search](../chapters/graph-search.llms.md#def-bfs)) removes the vertices of $T$ from its queue ([Definition: Queue](../chapters/graph-search.llms.md#def-queue)).

> **NOTE:**
>
> **Example 6 (Breadth-first search from the root of** $B$) [Table 1](#tbl-level-order-trace) follows [`bfs`](../chapters/graph-search.llms.md#def-bfs) on the drawing of the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $B$ of [Example: A binary tree with nine vertices](../chapters/binary-trees.llms.md#exm-binary-tree) from its root $m$, with the [adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list) of [Definition 4](#def-level-order). Each column is one pass: it removes $v$, marks each $u$, and ends with the [queue](../chapters/graph-search.llms.md#def-queue) $Q$.
>
> | $v$       |  $m$   |    $f$    |     $t$      |    $c$    |    $h$    |
> |:----------|:------:|:---------:|:------------:|:---------:|:---------:|
> | $u$       | $f, t$ |  $c, h$   |    $r, w$    |   none    |    $j$    |
> | `dist[u]` |   1    |     2     |      2       |           |     3     |
> | $Q$       | $f, t$ | $t, c, h$ | $c, h, r, w$ | $h, r, w$ | $r, w, j$ |
>
> Table 1: The first five passes of [breadth-first search](../chapters/graph-search.llms.md#def-bfs) from the root of the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $B$.

> **NOTE:**
>
> **Example 7 (Level order of** $B$) The table of [Example 6](#exm-level-order-trace) ends with $r, w, j$ in the [queue](../chapters/graph-search.llms.md#def-queue). The next pass of [`bfs`](../chapters/graph-search.llms.md#def-bfs) removes $r$ and marks $p$ with the label 3. The last three passes remove $w$, $j$, and $p$. So `bfs` removes the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) of the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) $B$ in the order
>
> $$m, f, t, c, h, r, w, j, p.
> \tag{10}$$
>
> This [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) is the [level order](#def-level-order) of $B$. It is the list of [Solution 3](#sol-level-by-level), which [Figure 4](#fig-level-order) numbers on the drawing of $B$. Each label `dist[u]` is the [level](../chapters/rooted-trees.llms.md#def-tree-level) of $u$.

> **NOTE:**
>
> *Remark 5* (A marked vertex is not added again). In [Table 1](#tbl-level-order-trace), the pass that removes $f$ reads the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of $f$ in the [adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list) of [Definition 4](#def-level-order): its [parent](../chapters/rooted-trees.llms.md#def-tree-parent) $m$, then $c$ and $h$, the roots of its [subtrees](../chapters/rooted-trees.llms.md#def-subtree). [`bfs`](../chapters/graph-search.llms.md#def-bfs) has already marked $m$, so only $c$ and $h$ join $Q$.

> **NOTE:**
>
> **Lemma 1 (Breadth-first search removes vertices in order of their labels)** Let $G$ and $s$ be as in [Definition: Breadth-first search](../chapters/graph-search.llms.md#def-bfs). Then `bfs(G, s)` removes the vertices from its queue ([Definition: Queue](../chapters/graph-search.llms.md#def-queue)) with their labels $\texttt{dist}$ in nondecreasing order.

> **NOTE:**
>
> *Proof*. Let $I$ be the statement that, if $x_1, \ldots, x_k$ are the vertices in the queue $Q$ from front to back, then
>
> $$\texttt{dist}[x_1] \le \texttt{dist}[x_2] \le \cdots \le \texttt{dist}[x_k] \le \texttt{dist}[x_1] + 1.$$
>
> $I$ holds at the first test of the loop. Then $Q$ holds only $s$, and $\texttt{dist}[s] \le \texttt{dist}[s] + 1$.
>
> $I$ is a loop invariant. Suppose $I$ holds at a test, and the pass removes $v = x_1$. The vertices $x_2, \ldots, x_k$ that remain have labels in nondecreasing order, each from $\texttt{dist}[v]$ to $\texttt{dist}[v] + 1$. Every vertex the pass adds goes to the back, with the label $\texttt{dist}[v] + 1$, which is at least every label before it. So the labels in $Q$ are still in nondecreasing order. Each of them is at most $\texttt{dist}[v] + 1$, and the new first label is at least $\texttt{dist}[v]$, so the last label is at most the new first label plus 1. So $I$ holds at the next test, and $I$ is a loop invariant, by [Theorem 1 in Loop Invariants (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#thm-loop-invariant).
>
> **The labels never decrease.** Suppose a pass removes $v$, and the next pass removes $w$. At the test between them, $I$ holds, and $w$ is at the front of $Q$. Every label in $Q$ at that test is either the label of a vertex that was behind $v$, which is at least $\texttt{dist}[v]$ by $I$ before the pass, or $\texttt{dist}[v] + 1$. So $\texttt{dist}[w] \ge \texttt{dist}[v]$.

> **NOTE:**
>
> **Theorem 2 (Level order goes level by level)** In the level order ([Definition 4](#def-level-order)) of a binary tree that is not empty, every vertex at level $k$ ([Definition: Level](../chapters/rooted-trees.llms.md#def-tree-level)) comes before every vertex at level $k + 1$.

> **NOTE:**
>
> *Proof*. Let $T$ and $r$ be as in [Definition 4](#def-level-order). For each vertex $v$, a walk ([Definition: Walk](../chapters/walks.llms.md#def-walk)) from $r$ to $v$ of the smallest length is a path ([Theorem: A shortest walk is a path](../chapters/walks.llms.md#thm-walk-path)), and the only path from $r$ to $v$ ([Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths)) has length $\operatorname{level}(v)$, so $\operatorname{dist}(r, v) = \operatorname{level}(v)$ ([Definition: Distance](../chapters/graph-search.llms.md#def-graph-distance)). Since $T$ is connected, [Theorem: Breadth-first search finds distances](../chapters/graph-search.llms.md#thm-bfs-distance) says that `bfs(T, r)` marks every vertex $v$, with $\texttt{dist}[v] = \operatorname{dist}(r, v) = \operatorname{level}(v)$. By [Lemma 1](#lem-bfs-order), the vertices leave the queue with their labels $\texttt{dist}$ in nondecreasing order. So the levels of the vertices in the level order never decrease, and every vertex at level $k$ comes before every vertex at level $k + 1$.

# 3 Binary trees in Racket

> **NOTE:**
>
> **Exercise 4 (A binary tree in Racket)** In Racket, store the empty tree ([Definition: Binary tree](../chapters/binary-trees.llms.md#def-binary-tree)) as `'()`, and ${\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$ as the list `(list x L R)` of its label and its two [subtrees](../chapters/rooted-trees.llms.md#def-subtree). The binary tree $B$ of [Example: A binary tree with nine vertices](../chapters/binary-trees.llms.md#exm-binary-tree) is then
>
> ``` racket
> (define B
>   '(m (f (c () ())
>          (h () (j () ())))
>       (t (r (p () ()) ())
>          (w () ()))))
> ```
>
> `(second L)` and `(third L)` return the second and the third element of a list `L`. What does `(first (second (third B)))` return?

> **NOTE:**
>
> *Solution 4*. It returns `'r`. `(third B)` is the right subtree of $B$, `'(t (r (p () ()) ()) (w () ()))`. Its second element is its left subtree, `'(r (p () ()) ())`, and the first element of that is its label, `'r`.
>
> Racket returns the same values:
>
> ``` racket
> (third B)
> ; '(t (r (p () ()) ()) (w () ()))
> (second (third B))
> ; '(r (p () ()) ())
> (first (second (third B)))
> ; 'r
> ```

> **NOTE:**
>
> **Example 8 (Preorder in Racket)** `preorder` follows the definition of [preorder](#def-preorder). `(append L M)` is the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of the [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of `L`, then those of `M`.
>
> Show code
>
> ``` racket
> (define (preorder T)
>   (if (empty? T)
>       empty
>       (cons (first T)
>             (append (preorder (second T))
>                     (preorder (third T))))))
>
> (preorder B)
> ; '(m f c h j t r p w)
> ```
>
> `B` is the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) of [Exercise 4](#exr-racket-tree).

> **NOTE:**
>
> **Example 9 (Inorder in Racket)** `inorder` follows the definition of [inorder](#def-inorder). `(append L M)` is the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of the [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of `L`, then those of `M`.
>
> Show code
>
> ``` racket
> (define (inorder T)
>   (if (empty? T)
>       empty
>       (append (inorder (second T))
>               (cons (first T)
>                     (inorder (third T))))))
>
> (inorder B)
> ; '(c f h j m p r t w)
> ```
>
> `B` is the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) of [Exercise 4](#exr-racket-tree).

> **NOTE:**
>
> **Example 10 (Postorder in Racket)** `postorder` follows the definition of [postorder](#def-postorder). `(append L M N)` is the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of the [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of `L`, then those of `M`, then those of `N`.
>
> Show code
>
> ``` racket
> (define (postorder T)
>   (if (empty? T)
>       empty
>       (append (postorder (second T))
>               (postorder (third T))
>               (list (first T)))))
>
> (postorder B)
> ; '(c j h f p r w t m)
> ```
>
> `B` is the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) of [Exercise 4](#exr-racket-tree).

> **NOTE:**
>
> **Example 11 (Size in Racket)** `size` follows the [recursive definition](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-definition) of the [size of a binary tree](../chapters/binary-trees.llms.md#def-binary-size):
>
> Show code
>
> ``` racket
> (define (size T)
>   (if (empty? T)
>       0
>       (+ 1 (size (second T)) (size (third T)))))
>
> (size B)
> ; 9
> ```
>
> `B` is the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) of [Exercise 4](#exr-racket-tree), which has nine [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges).

> **NOTE:**
>
> **Example 12 (Height in Racket)** `height` follows the [recursive definition](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-definition) of the [height of a binary tree](../chapters/binary-trees.llms.md#def-binary-height). `(max a b)` returns the larger of the numbers `a` and `b`.
>
> Show code
>
> ``` racket
> (define (height T)
>   (if (empty? T)
>       -1
>       (+ 1 (max (height (second T)) (height (third T))))))
>
> (height B)
> ; 3
> (height '())
> ; -1
> ```
>
> `B` is the [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) of [Exercise 4](#exr-racket-tree), and `'()` is the [empty tree](../chapters/binary-trees.llms.md#def-binary-tree).

> **NOTE:**
>
> *Remark 6* (Level order with a queue of subtrees). To write the labels of a [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) in [level order](#def-level-order) in Racket, keep a [queue](../chapters/graph-search.llms.md#def-queue) of [subtrees](../chapters/binary-trees.llms.md#def-binary-tree) instead of [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges). The queue starts with the whole binary tree.
>
> - Removing a subtree that is not empty writes the label of its root, and adds its left and right subtrees at the back. In the same way, removing a [parent](../chapters/rooted-trees.llms.md#def-tree-parent) in [`bfs`](../chapters/graph-search.llms.md#def-bfs) adds its [children](../chapters/rooted-trees.llms.md#def-tree-child).
> - Removing an [empty tree](../chapters/binary-trees.llms.md#def-binary-tree) writes nothing and adds nothing.

> **NOTE:**
>
> **Example 13 (One step of level order in Racket)** `level-loop` takes a [queue](../chapters/graph-search.llms.md#def-queue) of [binary trees](../chapters/binary-trees.llms.md#def-binary-tree), and returns the labels in the order in which the method of [Remark 6](#rem-subtree-queue) writes them. Each call with a nonempty queue removes the front, which [`let*`](../chapters/graph-search.llms.md#exm-racket-let) names `T`. [`append`](../chapters/graph-search.llms.md#exm-racket-append) adds to the back.
>
> Show code
>
> ``` racket
> (define (level-loop queue)
>   (if (empty? queue)
>       empty
>       (let* ([T (first queue)]
>              [others (rest queue)])
>         (if (empty? T)
>             (level-loop others)
>             (cons (first T)
>                   (level-loop
>                    (append others
>                            (list (second T) (third T)))))))))
> ```

> **NOTE:**
>
> **Example 14 (Level order in Racket)** `level-order` starts `level-loop` of [Example 13](#exm-racket-level-loop) with a [queue](../chapters/graph-search.llms.md#def-queue) that holds only the whole [binary tree](../chapters/binary-trees.llms.md#def-binary-tree) `T`:
>
> Show code
>
> ``` racket
> (define (level-order T)
>   (level-loop (list T)))
>
> (level-order B)
> ; '(m f t c h r w j p)
> ```
>
> For `B`, the binary tree of [Exercise 4](#exr-racket-tree), the result is the [level order](#def-level-order) of [Example 7](#exm-level-order).

# Definitions on this page

- [Definition 1 (Preorder)](#def-preorder)
- [Definition 2 (Inorder)](#def-inorder)
- [Definition 3 (Postorder)](#def-postorder)
- [Definition 4 (Level order)](#def-level-order)

# References

\[1\]

Wiktionary contributors, “Preorder — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/preorder>

\[2\]

Wikipedia contributors, “Tree traversal — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Tree_traversal>

\[3\]

Wiktionary contributors, “Inorder — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/inorder>

\[4\]

Wiktionary contributors, “Postorder — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/postorder>

\[5\]

OpenDSA Project Contributors, “CS3 data structures & algorithms.” 2026. Available: <https://opendsa-server.cs.vt.edu/OpenDSA/Books/CS3/html/>

Back to top
