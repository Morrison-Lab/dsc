# Binary Trees

Code

Ordered rooted trees, binary trees, and how many vertices a binary tree of a given height can have

Published

Last modified: 2026-12-20 19:20:52 (PST)

> **NOTE:**
>
> Ordered rooted trees, and binary trees with their left and right subtrees, come from Kameron Decker Harris’s Fall 2026 lecture notes on trees. The notes’ $m$-ary trees, full $m$-ary trees, balanced trees, and the counting theorems for them are left out. A bound on the number of vertices of a binary tree of a given height is in their place. The proofs, the examples and the exercises are new.

# 1 Binary trees

> **NOTE:**
>
> **Exercise 1 (Shapes with three vertices)** A binary tree is either empty, or a root together with two binary trees, a left one and a right one, drawn below the root to its left and to its right. Ignoring the names of the vertices, how many binary trees have exactly three vertices?

> **NOTE:**
>
> *Solution 1*. Five, drawn in [Figure 1](#fig-three-vertices). The root is one of the three vertices, so the left and right binary trees have two vertices between them: 2 and 0, 1 and 1, or 0 and 2. There is one binary tree with no vertices, the empty one, and one with one vertex, a root with two empty binary trees. There are two with two vertices: a root with one vertex in its left binary tree, or in its right one. So there are $2 \cdot 1 + 1 \cdot 1 + 1 \cdot 2 = 5$ binary trees with three vertices.
>
> [![Five small trees of three unlabeled points each. The first goes down to the left twice. The second goes down to the left and then to the right. The third has a root with one point below it to the left and one below it to the right. The fourth goes down to the right and then to the left. The fifth goes down to the right twice.](../images/trees-three-vertices.png)](../images/trees-three-vertices.png "Figure 1: The five binary trees with three vertices.")
>
> Figure 1: The five binary trees with three vertices.

> **NOTE:**
>
> **Definition 1 (Ordered rooted tree)** An **[ordered](https://en.wiktionary.org/wiki/ordered) [rooted tree](https://en.wiktionary.org/wiki/rooted_tree)** ([Wikipedia contributors 2026b](#ref-wikipedia_tree_graph_theory)) is a rooted tree ([Definition: Rooted tree](../chapters/rooted-trees.llms.md#def-rooted-tree)) in which the children ([Definition: Child](../chapters/rooted-trees.llms.md#def-tree-child)) of each vertex are listed in an order: a first child, a second child, and so on. We draw the children of each vertex from left to right in their order.

> **NOTE:**
>
> **Example 1 (The order of the calls)** In the phone tree ([Example: The phone tree](../chapters/rooted-trees.llms.md#exm-phone-tree)), list the children of each member in the order of their calls: $a$ calls $b$, then $c$, then $d$, and $b$ calls $e$, then $f$. This makes the phone tree an ordered rooted tree ([Definition 1](#def-ordered-rooted-tree)), drawn in [Figure](../chapters/rooted-trees.llms.md#fig-phone). If $a$ called $d$ first, the ordered rooted tree would be different, although the rooted tree would be the same.

> **NOTE:**
>
> **Definition 2 (Binary tree)** Let $A$ be a set ([Definition 1 in Sets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set)) of labels. The set of **binary trees** with labels in $A$ ([Wikipedia contributors 2026a](#ref-wikipedia_binary_tree)) is the recursively defined set ([Definition 2 in Recursion (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-set)) with
>
> - base case: the *empty tree*, written $\mathtt{nil}$, is a binary tree;
> - recursive rule: if $x \in A$ and $L$ and $R$ are binary trees, then $\operatorname{node}(x, L, R)$ is a binary tree, whose *root* has the label $x$, and whose *left subtree* is $L$ and *right subtree* is $R$.
>
> The vertices of $\operatorname{node}(x, L, R)$ are its root and the vertices of $L$ and of $R$; the empty tree has no vertices. The root, the vertices of $L$ and the vertices of $R$ are taken as different vertices, even when $L$ and $R$ are the same binary tree: a vertex is a position in the tree, such as “the root of the left subtree”, and its label is the element of $A$ at that position. So $\operatorname{node}(x, L, R)$ has one more vertex than $L$ and $R$ together, and two vertices may have the same label.

> **NOTE:**
>
> *Remark 1* (Writing a binary tree with one vertex). For a label $x$, we write $\operatorname{single}(x)$ for $\operatorname{node}(x, \mathtt{nil}, \mathtt{nil})$, the binary tree ([Definition 2](#def-binary-tree)) whose only vertex is its root, labeled $x$.

> **NOTE:**
>
> **Example 2 (A binary tree with nine vertices)** With $\operatorname{single}$ as in [Remark 1](#rem-single), the recursive rule of binary trees ([Definition 2](#def-binary-tree)) builds
>
> $$\begin{aligned}
> B_1 &= \operatorname{node}\mathopen{}\left(f, \operatorname{single}(c), \operatorname{node}\mathopen{}\left(h, \mathtt{nil}, \operatorname{single}(j)\right)\mathclose{}\right)\mathclose{},
> \\ B_2 &= \operatorname{node}\mathopen{}\left(t, \operatorname{node}\mathopen{}\left(r, \operatorname{single}(p), \mathtt{nil}\right)\mathclose{}, \operatorname{single}(w)\right)\mathclose{},
> \\ B &= \operatorname{node}(m, B_1, B_2).
> \end{aligned}$$
>
> The binary tree $B$ has the nine vertices labeled $m$, $f$, $c$, $h$, $j$, $t$, $r$, $p$ and $w$. Its root is labeled $m$, its left subtree is $B_1$ and its right subtree is $B_2$. [Figure 2](#fig-binary) draws it.
>
> [![Nine labeled points in four rows. Row 1 holds m. Row 2 holds f, below m to the left, and t, below m to the right. Row 3 holds c, below f to the left, h, below f to the right, r, below t to the left, and w, below t to the right. Row 4 holds j, below h to the right, and p, below r to the left.](../images/trees-binary.png)](../images/trees-binary.png "Figure 2: The binary tree B.")
>
> Figure 2: The binary tree $B$.

> **NOTE:**
>
> *Remark 2* (A binary tree as a rooted tree). We draw $\operatorname{node}(x, L, R)$ ([Definition 2](#def-binary-tree)) with its root at the top, the drawing of $L$ below it to the left, and the drawing of $R$ below it to the right, with an edge from the root to the root of each of $L$ and $R$ that is not empty. The drawing of a binary tree that is not empty is a tree ([Definition: Tree](../chapters/trees.llms.md#def-tree)), and with the root of the binary tree as its root it is a rooted tree ([Definition: Rooted tree](../chapters/rooted-trees.llms.md#def-rooted-tree)), in which each vertex has at most two children ([Definition: Child](../chapters/rooted-trees.llms.md#def-tree-child)): the roots of its subtrees that are not empty. Levels ([Definition: Level](../chapters/rooted-trees.llms.md#def-tree-level)), height ([Definition: Height](../chapters/rooted-trees.llms.md#def-tree-height)), leaves ([Definition: Leaf](../chapters/rooted-trees.llms.md#def-tree-leaf)) and the other words for rooted trees apply to a binary tree through its drawing. The empty tree has no drawing, since a graph has at least one vertex.
>
> In a binary tree $T$ that is not empty, each vertex $v$ is the root of exactly one of the binary trees $\operatorname{node}(y, L_v, R_v)$ from which the recursive rule builds $T$, and $L_v$ and $R_v$ are the *left subtree* and *right subtree* of $v$. For the root of $T$, they are the left and right subtrees of $T$. When $L_v$ is not empty, its root is a child of $v$, and the drawing of $L_v$ is the subtree ([Definition: Subtree](../chapters/rooted-trees.llms.md#def-subtree)) of the drawing of $T$ rooted at that child, since the descendants ([Definition: Descendant](../chapters/rooted-trees.llms.md#def-descendant)) of that child are the vertices of $L_v$. The same holds for $R_v$.
>
> The drawing is a tree, by structural induction ([Definition 15 in Recursion (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-structural-induction)). It is connected, since the root is joined to the roots of the subtrees that are not empty, whose drawings are connected. Every edge of the drawing of $\operatorname{node}(x, L, R)$ lies in the drawing of $L$, lies in the drawing of $R$, or joins the root to the root of $L$ or of $R$. A cycle cannot lie in the drawing of $L$ or of $R$, which have no cycles, so it uses an edge at the root, say the edge to the root of $L$. Then the cycle has a vertex in the drawing of $L$ and a vertex, the root, outside it. Going once around the cycle, it crosses between the drawing of $L$ and the rest at least twice, each time along an edge with one endpoint in the drawing of $L$ and the other outside it. But there is only one such edge, and a cycle uses each edge once. So the drawing has no cycles.

> **NOTE:**
>
> **Example 3 (Left is not right)** The binary trees ([Definition 2](#def-binary-tree)), with $\operatorname{single}$ as in [Remark 1](#rem-single),
>
> $$\operatorname{node}\mathopen{}\left(x, \operatorname{single}(y), \mathtt{nil}\right)\mathclose{}
> \quad \text{and} \quad
> \operatorname{node}\mathopen{}\left(x, \mathtt{nil}, \operatorname{single}(y)\right)\mathclose{}$$
>
> are different: $y$ is the root of the left subtree of the first, and of the right subtree of the second. [Figure 3](#fig-left-right) draws them. As rooted trees ([Remark 2](#rem-binary-drawing)), they are the same: a root $x$ with one child $y$. So a binary tree says more than its rooted tree: it says whether each child is on the left or on the right.
>
> [![Two small trees. On the left, x with y below it to the left. On the right, x with y below it to the right.](../images/trees-left-right.png)](../images/trees-left-right.png "Figure 3: Two different binary trees with the same rooted tree.")
>
> Figure 3: Two different binary trees with the same rooted tree.

> **NOTE:**
>
> *Remark 3* (Size and height, recursively). For a [binary tree](#def-binary-tree) $T$, we denote its number of vertices by $\operatorname{size}(T)$, and the [height](../chapters/rooted-trees.llms.md#def-tree-height) of its drawing ([Remark 2](#rem-binary-drawing)) by ${h\mathopen{}\left(T\right)\mathclose{}}$, with ${h\mathopen{}\left(\mathtt{nil}\right)\mathclose{}} = -1$ for the empty binary tree. These follow the recursive definition of binary trees:
>
> $$\begin{aligned}
> \operatorname{size}(\mathtt{nil}) &= 0,
> \\ \operatorname{size}\mathopen{}\left(\operatorname{node}(x, L, R)\right)\mathclose{} &= 1 + \operatorname{size}(L) + \operatorname{size}(R),
> \\ {h\mathopen{}\left(\operatorname{node}(x, L, R)\right)\mathclose{}} &= 1 + {\max\mathopen{}\left({h\mathopen{}\left(L\right)\mathclose{}}, {h\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}}.
> \end{aligned}$$
>
> For the height: in the drawing of $\operatorname{node}(x, L, R)$, the path from the root to a vertex $v$ of $L$ is the root followed by the path from the root of $L$ to $v$ in the drawing of $L$ ([Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths)), so the level of $v$ is one more than its level in $L$, and the same holds for $R$. So the largest level is 0 when $L$ and $R$ are both empty, and otherwise 1 plus the largest height of the subtrees that are not empty. With ${h\mathopen{}\left(\mathtt{nil}\right)\mathclose{}} = -1$, both cases give the formula above.

> **NOTE:**
>
> **Theorem 1 (A short binary tree has few vertices)** For every binary tree $T$ ([Definition 2](#def-binary-tree)), with size and height as in [Remark 3](#rem-size-height),
>
> $$\operatorname{size}(T) \le 2^{{h\mathopen{}\left(T\right)\mathclose{}} + 1} - 1.$$

> **NOTE:**
>
> *Proof*. We use structural induction ([Definition 15 in Recursion (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-structural-induction)) on $T$.
>
> **Base case.** $\operatorname{size}(\mathtt{nil}) = 0 = 2^{-1 + 1} - 1$.
>
> **Inductive step.** Let $T = \operatorname{node}(x, L, R)$, where $L$ and $R$ satisfy the inequality. By [Remark 3](#rem-size-height), ${h\mathopen{}\left(L\right)\mathclose{}} \le {h\mathopen{}\left(T\right)\mathclose{}} - 1$ and ${h\mathopen{}\left(R\right)\mathclose{}} \le {h\mathopen{}\left(T\right)\mathclose{}} - 1$. Then, using the formula for size in [Remark 3](#rem-size-height) first,
>
> $$\begin{aligned}
> \operatorname{size}(T)
> &= 1 + \operatorname{size}(L) + \operatorname{size}(R)
> && \text{(formula for size)}
> \\&\le 1 + \mathopen{}\left(2^{{h\mathopen{}\left(L\right)\mathclose{}} + 1} - 1\right)\mathclose{} + \mathopen{}\left(2^{{h\mathopen{}\left(R\right)\mathclose{}} + 1} - 1\right)\mathclose{}
> && \text{(induction hypothesis)}
> \\&\le 1 + \mathopen{}\left(2^{{h\mathopen{}\left(T\right)\mathclose{}}} - 1\right)\mathclose{} + \mathopen{}\left(2^{{h\mathopen{}\left(T\right)\mathclose{}}} - 1\right)\mathclose{}
> \\&= 2^{{h\mathopen{}\left(T\right)\mathclose{}} + 1} - 1.
> \end{aligned}$$
>
> By structural induction, the inequality holds for every binary tree.

> **NOTE:**
>
> **Example 4 (Using the bound)**  
>
> - The binary tree $B$ of [Example 2](#exm-binary-tree) has size 9 and height 3, and $9 \le 2^{4} - 1 = 15$, as [Theorem 1](#thm-binary-size) says.
> - The binary tree $\operatorname{node}\mathopen{}\left(d, \operatorname{node}\mathopen{}\left(b, \operatorname{single}(a), \operatorname{single}(c)\right)\mathclose{}, \operatorname{node}\mathopen{}\left(f, \operatorname{single}(e), \operatorname{single}(g)\right)\mathclose{}\right)\mathclose{}$ (with $\operatorname{single}$ as in [Remark 1](#rem-single)) has size 7 and height 2, and $7 = 2^{3} - 1$, so the bound can be reached.
> - A binary tree with 1000 vertices has height at least 9: a binary tree of height at most 8 has at most $2^{9} - 1 = 511$ vertices.

# Definitions on this page

- [Definition 1 (Ordered rooted tree)](#def-ordered-rooted-tree)
- [Definition 2 (Binary tree)](#def-binary-tree)

# References

Wikipedia contributors. 2026a. *Binary Tree — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Binary_tree>.

Wikipedia contributors. 2026b. *Tree (Graph Theory) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Tree_(graph_theory)>.

Back to top
