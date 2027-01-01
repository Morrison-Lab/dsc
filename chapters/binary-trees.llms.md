# Binary Trees

Code

Ordered rooted trees, binary trees, and how many vertices a binary tree of a given height can have

Published

Last modified: 2026-12-31 19:18:42 (PST)

> **NOTE:**
>
> [Ordered rooted trees](#def-ordered-rooted-tree), and [binary trees](#def-binary-tree) with their left and right subtrees, come from Kameron Decker Harris’s Fall 2026 lecture notes on trees. The notes’ $m$-ary trees, [full](../chapters/rooted-trees.llms.md#def-full-m-ary-tree) $m$-ary trees, and the counting theorems for them are on the [Rooted Trees](../chapters/rooted-trees.llms.md) page. Balanced trees are left out. The [bound on the size from the height](#thm-binary-size) is added here. The proofs, the examples and the exercises are new.

# 1 Ordered trees and binary trees

> **NOTE:**
>
> **Exercise 1 (Shapes with three vertices)** A binary tree is either empty, or a root together with two binary trees, a left one and a right one, drawn below the root to its left and to its right. Ignoring the names of the vertices, how many binary trees have exactly three vertices?

> **NOTE:**
>
> *Solution 1*. Five, drawn in [Figure 1](#fig-three-vertices). The root is one of the three vertices, so the left and right binary trees have two vertices between them: 2 and 0, 1 and 1, or 0 and 2. There is one binary tree with no vertices, the empty one, and one with one vertex, a root with two empty binary trees. There are two with two vertices: a root with one vertex in its left binary tree, or in its right one. So there are $2 \cdot 1 + 1 \cdot 1 + 1 \cdot 2 = 5$ binary trees with three vertices.
>
> [![Five small trees of three unlabeled points each. The first goes down to the left twice. The second goes down to the left and then to the right. The third has a root with one point below it to the left and one below it to the right. The fourth goes down to the right and then to the left. The fifth goes down to the right twice.](../images/trees-three-vertices.svg)](../images/trees-three-vertices.svg "Figure 1: The five binary trees with three vertices.")
>
> Figure 1: The five binary trees with three vertices.

> **NOTE:**
>
> **Definition 1 (Ordered rooted tree)** An **[ordered](https://en.wiktionary.org/wiki/ordered) [rooted tree](https://en.wiktionary.org/wiki/rooted_tree)** [\[1\]](#ref-wikipedia_tree_graph_theory) is a rooted tree ([Definition: Rooted tree](../chapters/rooted-trees.llms.md#def-rooted-tree)) in which the children ([Definition: Child](../chapters/rooted-trees.llms.md#def-tree-child)) of each vertex are listed in an order: a first child, a second child, and so on. We draw the children of each vertex from left to right in their order.

> **NOTE:**
>
> **Example 1 (The order of the calls)** In the phone tree ([Example: The phone tree](../chapters/rooted-trees.llms.md#exm-phone-tree)), list the children of each member in the order of their calls: $a$ calls $b$, then $c$, then $d$, and $b$ calls $e$, then $f$. This makes the phone tree an ordered rooted tree ([Definition 1](#def-ordered-rooted-tree)), drawn in [Figure](../chapters/rooted-trees.llms.md#fig-phone). If $a$ called $d$ first, the ordered rooted tree would be different, although the rooted tree would be the same.

> **NOTE:**
>
> **Definition 2 (Binary tree)** Let $A$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of labels. The set of **binary trees** with labels in $A$ is the [recursively defined set](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-set) with these two rules [\[2\]](#ref-wiktionary_binary_tree), [\[3\]](#ref-wikipedia_binary_tree):
>
> - base case: the *empty tree*, denoted $\mathtt{nil}$, is a binary tree;
> - recursive rule: if $x \in A$ and $L$ and $R$ are binary trees, then ${\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$ is a binary tree, whose *root* has the label $x$, whose *left subtree* is $L$, and whose *right subtree* is $R$.
>
> The *vertices* of ${\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$ are its root, the vertices of $L$, and the vertices of $R$, all different even when $L = R$. The empty tree has no vertices.

> **NOTE:**
>
> *Remark 1* (Vertices and labels). A [vertex](#def-binary-tree) is a position in the [binary tree](#def-binary-tree) ${\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$, such as “the root of the left [subtree](#def-binary-tree)”, and its label is the [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of the set $A$ of labels at that position.
>
> - The root, the vertices of $L$, and the vertices of $R$ are different vertices, even when $L$ and $R$ are the same binary tree. So ${\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$ has one more vertex than $L$ and $R$ together.
> - Two vertices may have the same label.

> **NOTE:**
>
> *Remark 2* (Writing a binary tree with one vertex). For a label $x$, let ${\operatorname{single}\mathopen{}\left(x\right)\mathclose{}}$ denote ${\operatorname{node}\mathopen{}\left(x, \mathtt{nil}, \mathtt{nil}\right)\mathclose{}}$, the [binary tree](#def-binary-tree) whose only vertex is its root, labeled $x$.

> **NOTE:**
>
> **Example 2 (A binary tree with nine vertices)** With $\operatorname{single}$ as in [Remark 2](#rem-single), the recursive rule of [binary trees](#def-binary-tree) builds
>
> $$\begin{aligned}B_1 &= {\operatorname{node}\mathopen{}\left(f, {\operatorname{single}\mathopen{}\left(c\right)\mathclose{}}, {\operatorname{node}\mathopen{}\left(h, \mathtt{nil}, {\operatorname{single}\mathopen{}\left(j\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}},
> \\ B_2 &= {\operatorname{node}\mathopen{}\left(t, {\operatorname{node}\mathopen{}\left(r, {\operatorname{single}\mathopen{}\left(p\right)\mathclose{}}, \mathtt{nil}\right)\mathclose{}}, {\operatorname{single}\mathopen{}\left(w\right)\mathclose{}}\right)\mathclose{}},
> \\ B &= {\operatorname{node}\mathopen{}\left(m, B_1, B_2\right)\mathclose{}}.
> \end{aligned}
> \tag{1}$$
>
> The binary tree $B$ has the nine [vertices](#def-binary-tree) labeled $m$, $f$, $c$, $h$, $j$, $t$, $r$, $p$, and $w$. Its root is labeled $m$, its left [subtree](#def-binary-tree) is $B_1$, and its right subtree is $B_2$.

> **NOTE:**
>
> *Remark 3* (A binary tree as a rooted tree). We draw a [binary tree](#def-binary-tree) ${\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$ with its root at the top, the drawing of $L$ below it to the left, and the drawing of $R$ below it to the right. The root has an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) to the root of each of $L$ and $R$ that is not empty.
>
> The drawing of a binary tree that is not empty is a [tree](../chapters/trees.llms.md#def-tree), as [Lemma 1](#lem-binary-drawing) shows, so it is a [rooted tree](../chapters/rooted-trees.llms.md#def-rooted-tree) with the same root. Each [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) has at most two [children](../chapters/rooted-trees.llms.md#def-tree-child): the roots of its [subtrees](#def-binary-tree) that are not empty. [Level](../chapters/rooted-trees.llms.md#def-tree-level), [height](../chapters/rooted-trees.llms.md#def-tree-height), [leaf](../chapters/rooted-trees.llms.md#def-tree-leaf), and the other words for rooted trees apply to a binary tree through its drawing. The [empty tree](#def-binary-tree) has no drawing, since a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) has at least one vertex.

> **NOTE:**
>
> **Lemma 1 (The drawing of a binary tree is a tree)** If $T$ is a [binary tree](#def-binary-tree) that is not empty, then the drawing of $T$ is a [tree](../chapters/trees.llms.md#def-tree).

> **NOTE:**
>
> *Proof*. We use [structural induction](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-structural-induction) on $T$. Let $T = {\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$ be a [binary tree](#def-binary-tree), where each of $L$ and $R$ is empty or has a drawing that is a [tree](../chapters/trees.llms.md#def-tree).
>
> **The drawing of** $T$ is [connected](../chapters/walks.llms.md#def-connected). The root has an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) to the root of each of $L$ and $R$ that is not empty, and the drawings of $L$ and $R$ are connected.

> **NOTE:**
>
> *Proof* (continued). **The drawing of** $T = {\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$ has no [cycles](../chapters/walks.llms.md#def-graph-cycle). Each [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) of the drawing lies in the drawing of $L$, lies in the drawing of $R$, or is one of the edges between the root and the roots of $L$ and $R$. By the [induction hypothesis](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-structural-induction), the drawing of each of $L$ and $R$ that is not empty is a [tree](../chapters/trees.llms.md#def-tree), so it has no cycles. So a cycle would use an edge at the root, say the edge to the root of $L$. Once around, the cycle would go into the drawing of $L$ and out of it, so it would cross between that drawing and the rest at least twice. But only one edge crosses, and a cycle uses each edge once. So the drawing of $T$ is [connected](../chapters/walks.llms.md#def-connected) and has no cycles, which makes it a tree.

> **NOTE:**
>
> **Example 3 (Drawing a binary tree)** [Figure 2](#fig-binary) draws the [binary tree](#def-binary-tree) $B$ of [Example 2](#exm-binary-tree).
>
> [![Nine labeled points in four rows. Row 1 holds m. Row 2 holds f, below m to the left, and t, below m to the right. Row 3 holds c, below f to the left, h, below f to the right, r, below t to the left, and w, below t to the right. Row 4 holds j, below h to the right, and p, below r to the left.](../images/trees-binary.svg)](../images/trees-binary.svg "Figure 2: The binary tree B with nine vertices, drawn from its root m down.")
>
> Figure 2: The [binary tree](#def-binary-tree) $B$ with nine [vertices](#def-binary-tree), drawn from its root $m$ down.

> **NOTE:**
>
> *Remark 4* (The left and right subtrees of a vertex). In a [binary tree](#def-binary-tree) $T$ that is not empty, each [vertex](#def-binary-tree) $v$ is the root of exactly one of the binary trees ${\operatorname{node}\mathopen{}\left(y, L_v, R_v\right)\mathclose{}}$ from which the recursive rule builds $T$. Then $L_v$ and $R_v$ are the left and right [subtrees](#def-binary-tree) of $v$. For the root of $T$, they are the left and right subtrees of $T$.
>
> When $L_v$ is not empty, its root is a [child](../chapters/rooted-trees.llms.md#def-tree-child) of $v$, and the drawing of $L_v$ is the [subtree](../chapters/rooted-trees.llms.md#def-subtree) of the drawing of $T$ rooted at that child, since the [descendants](../chapters/rooted-trees.llms.md#def-descendant) of that child are the vertices of $L_v$. The same holds for $R_v$.

> **NOTE:**
>
> **Example 4 (Left is not right)** With $\operatorname{single}$ as in [Remark 2](#rem-single), the [binary trees](#def-binary-tree)
>
> $${\operatorname{node}\mathopen{}\left(x, {\operatorname{single}\mathopen{}\left(y\right)\mathclose{}}, \mathtt{nil}\right)\mathclose{}}
> \quad \text{and} \quad
> {\operatorname{node}\mathopen{}\left(x, \mathtt{nil}, {\operatorname{single}\mathopen{}\left(y\right)\mathclose{}}\right)\mathclose{}}
> \tag{2}$$
>
> are different: $y$ is the root of the left subtree of the first, and of the right subtree of the second.
>
> [![Two small trees. On the left, x with y below it to the left. On the right, x with y below it to the right.](../images/trees-left-right.svg)](../images/trees-left-right.svg "Figure 3: Two different binary trees with the same rooted tree.")
>
> Figure 3: Two different binary trees with the same rooted tree.

> **NOTE:**
>
> *Remark 5* (A binary tree says more than its rooted tree). As [rooted trees](../chapters/rooted-trees.llms.md#def-rooted-tree), the two [binary trees](#def-binary-tree) of [Figure 3](#fig-left-right) are the same: a root $x$ with one [child](../chapters/rooted-trees.llms.md#def-tree-child) $y$. So a binary tree says more than its rooted tree: it says whether each child is on the left or on the right.

# 2 Size and height

> **NOTE:**
>
> **Definition 3 (Size of a binary tree)** The **size** of a [binary tree](#def-binary-tree) $T$ is the [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) ${\operatorname{size}\mathopen{}\left(T\right)\mathclose{}}$ [\[2\]](#ref-wiktionary_binary_tree), [\[4\]](#ref-wiktionary_size) defined recursively, following the two parts of the definition of a binary tree. The size of the [empty tree](#def-binary-tree) is
>
> $${\operatorname{size}\mathopen{}\left(\mathtt{nil}\right)\mathclose{}} \stackrel{\text{def}}{=}0,
> \tag{3}$$
>
> and the size of a binary tree built by the recursive rule is
>
> $${\operatorname{size}\mathopen{}\left({\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}\right)\mathclose{}} \stackrel{\text{def}}{=}1 + {\operatorname{size}\mathopen{}\left(L\right)\mathclose{}} + {\operatorname{size}\mathopen{}\left(R\right)\mathclose{}}.
> \tag{4}$$

> **NOTE:**
>
> **Example 5 (The size of** $B$, step by step) Take the [binary tree](#def-binary-tree) $B$ of [Example 2](#exm-binary-tree), with left [subtree](#def-binary-tree) $B_1$ and right subtree $B_2$, and work up from the bottom of [Figure 2](#fig-binary).
>
> - The binary tree ${\operatorname{single}\mathopen{}\left(p\right)\mathclose{}}$ has two empty subtrees, so its [size](#def-binary-size) is $1 + 0 + 0 = 1$.
> - ${\operatorname{node}\mathopen{}\left(r, {\operatorname{single}\mathopen{}\left(p\right)\mathclose{}}, \mathtt{nil}\right)\mathclose{}}$ has size $1 + 1 + 0 = 2$.
> - $B_2$ has size $1 + 2 + 1 = 4$.
>
> In the same way, $B_1$ has size 4, so
>
> $${\operatorname{size}\mathopen{}\left(B\right)\mathclose{}} = 1 + {\operatorname{size}\mathopen{}\left(B_1\right)\mathclose{}} + {\operatorname{size}\mathopen{}\left(B_2\right)\mathclose{}} = 1 + 4 + 4 = 9.
> \tag{5}$$

> **NOTE:**
>
> **Example 6 (The size at each vertex)** [Figure 4](#fig-binary-sizes) shows the [sizes](#def-binary-size) of the [binary trees](#def-binary-tree) that build $B$ of [Example 2](#exm-binary-tree).
>
> [![The binary tree B, with a black numbered disc beside each vertex. The root m has 9. Its children f and t have 4 each. Below f are c with 1, and h with 2. Below t are r with 2, and w with 1. In the bottom row, j and p have 1 each.](../images/trees-sizes.svg)](../images/trees-sizes.svg "Figure 4: The binary tree B. The number beside each vertex is the size of the binary tree whose root is that vertex.")
>
> Figure 4: The [binary tree](#def-binary-tree) $B$. The number beside each vertex is the [size](#def-binary-size) of the binary tree whose root is that vertex.

> **NOTE:**
>
> **Definition 4 (Height of a binary tree)**  
>
> The **height** of a [binary tree](#def-binary-tree) $T$ is the [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) ${h\mathopen{}\left(T\right)\mathclose{}}$ [\[2\]](#ref-wiktionary_binary_tree), [\[5\]](#ref-wiktionary_height) defined recursively, following the two parts of the definition of a binary tree. The height of the [empty tree](#def-binary-tree) is
>
> $${h\mathopen{}\left(\mathtt{nil}\right)\mathclose{}} \stackrel{\text{def}}{=}-1,
> \tag{6}$$
>
> and the height of a binary tree built by the recursive rule is
>
> $${h\mathopen{}\left({\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}\right)\mathclose{}} \stackrel{\text{def}}{=}1 + {\max\mathopen{}\left({h\mathopen{}\left(L\right)\mathclose{}}, {h\mathopen{}\left(R\right)\mathclose{}}\right)\mathclose{}}.
> \tag{7}$$

> **NOTE:**
>
> **Example 7 (The height of** $B$, step by step) Take the [binary tree](#def-binary-tree) $B$ of [Example 2](#exm-binary-tree), with left [subtree](#def-binary-tree) $B_1$ and right subtree $B_2$, and work up from the bottom of [Figure 2](#fig-binary).
>
> - The [height](#def-binary-height) of ${\operatorname{single}\mathopen{}\left(p\right)\mathclose{}}$ is $1 + {\max\mathopen{}\left(-1, -1\right)\mathclose{}} = 0$.
> - ${\operatorname{node}\mathopen{}\left(r, {\operatorname{single}\mathopen{}\left(p\right)\mathclose{}}, \mathtt{nil}\right)\mathclose{}}$ has height $1 + {\max\mathopen{}\left(0, -1\right)\mathclose{}} = 1$.
> - $B_2$ has height $1 + {\max\mathopen{}\left(1, 0\right)\mathclose{}} = 2$.
>
> In the same way, $B_1$ has height 2, so
>
> $${h\mathopen{}\left(B\right)\mathclose{}} = 1 + {\max\mathopen{}\left({h\mathopen{}\left(B_1\right)\mathclose{}}, {h\mathopen{}\left(B_2\right)\mathclose{}}\right)\mathclose{}} = 1 + {\max\mathopen{}\left(2, 2\right)\mathclose{}} = 3.
> \tag{8}$$

> **NOTE:**
>
> **Example 8 (The height at each vertex)** [Figure 5](#fig-binary-heights) shows the [heights](#def-binary-height) of the [binary trees](#def-binary-tree) that build $B$ of [Example 2](#exm-binary-tree).
>
> [![The binary tree B, with a black numbered disc beside each vertex. The root m has 3. Its children f and t have 2 each. Below f are c with 0, and h with 1. Below t are r with 1, and w with 0. In the bottom row, j and p have 0 each.](../images/trees-heights.svg)](../images/trees-heights.svg "Figure 5: The binary tree B. The number beside each vertex is the height of the binary tree whose root is that vertex.")
>
> Figure 5: The [binary tree](#def-binary-tree) $B$. The number beside each vertex is the [height](#def-binary-height) of the binary tree whose root is that vertex.

> **NOTE:**
>
> *Remark 6* (The size counts vertices). The [size of a binary tree](#def-binary-size) is its number of vertices. The [empty tree](#def-binary-tree) has none, and the vertices of ${\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$ are its root and the vertices of $L$ and of $R$.

> **NOTE:**
>
> *Remark 7* (The height measures the drawing). For a [binary tree](#def-binary-tree) that is not empty, the [height](#def-binary-height) is the [height of its drawing](../chapters/rooted-trees.llms.md#def-tree-height), the largest [level](../chapters/rooted-trees.llms.md#def-tree-level) of a vertex ([Remark 3](#rem-binary-drawing)). In the drawing of ${\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$, the [path](../chapters/walks.llms.md#def-graph-path) from the root to a vertex $v$ of $L$ is the root followed by the path from the root of $L$ to $v$ in the drawing of $L$ ([Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths)), so the level of $v$ is one more than its level in $L$. A vertex of $R$ also moves down one level. So the largest level is 0 when $L$ and $R$ are both empty, and otherwise 1 plus the largest height of the subtrees that are not empty. Giving the [empty tree](#def-binary-tree) the height $-1$ makes one formula cover both cases.

# 3 The most vertices a height allows

> **NOTE:**
>
> **Exercise 2 (The largest binary tree of a given height)** What is the largest [size](#def-binary-size) that a [binary tree](#def-binary-tree) of [height](#def-binary-height) $k$ can have?

> **NOTE:**
>
> *Solution 2*. Each [vertex](#def-binary-tree) has at most two [children](../chapters/rooted-trees.llms.md#def-tree-child), so a [level](../chapters/rooted-trees.llms.md#def-tree-level) has at most twice as many vertices as the level above, and exactly twice as many when the [binary tree](#def-binary-tree) is largest for its [height](#def-binary-height).
>
> | Height $k$ | Most vertices on each level | Largest [size](#def-binary-size) |
> |:----------:|:----------------------------|:--------------------------------:|
> |     0      | 1                           |                1                 |
> |     1      | 1, 2                        |                3                 |
> |     2      | 1, 2, 4                     |                7                 |
> |     3      | 1, 2, 4, 8                  |                15                |
>
> All four sizes fit the guess $2^{k + 1} - 1$, which is not yet proved.

> **NOTE:**
>
> **Theorem 1 (A short binary tree has few vertices)** The [size of a binary tree](#def-binary-size) is less than 2 to the power of one more than its [height](#def-binary-height). If $T$ is a [binary tree](#def-binary-tree), then
>
> $${\operatorname{size}\mathopen{}\left(T\right)\mathclose{}} \le 2^{{h\mathopen{}\left(T\right)\mathclose{}} + 1} - 1.
> \tag{9}$$

> **NOTE:**
>
> *Proof*. We use [structural induction](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-structural-induction) on $T$.
>
> **Base case.** The [empty tree](#def-binary-tree) has [size](#def-binary-size) 0 and [height](#def-binary-height) $-1$. Since $2^0 - 1 = 0$, both sides of [Equation 9](#eq-binary-size-bound) are 0.

> **NOTE:**
>
> *Proof* (continued). **Inductive step.** Let $T = {\operatorname{node}\mathopen{}\left(x, L, R\right)\mathclose{}}$ be a [binary tree](#def-binary-tree), where $L$ and $R$ satisfy [Equation 9](#eq-binary-size-bound). By [Definition 4](#def-binary-height), the heights of $L$ and $R$ are at most ${h\mathopen{}\left(T\right)\mathclose{}} - 1$. Then
>
> $$\begin{aligned}
> {\operatorname{size}\mathopen{}\left(T\right)\mathclose{}}
> &= 1 + {\operatorname{size}\mathopen{}\left(L\right)\mathclose{}} + {\operatorname{size}\mathopen{}\left(R\right)\mathclose{}}
> && \text{(definition of size)}
> \\&\le 1 + \mathopen{}\left(2^{{h\mathopen{}\left(L\right)\mathclose{}} + 1} - 1\right)\mathclose{} + \mathopen{}\left(2^{{h\mathopen{}\left(R\right)\mathclose{}} + 1} - 1\right)\mathclose{}
> && \text{(induction hypothesis)}
> \\&\le 1 + \mathopen{}\left(2^{{h\mathopen{}\left(T\right)\mathclose{}}} - 1\right)\mathclose{} + \mathopen{}\left(2^{{h\mathopen{}\left(T\right)\mathclose{}}} - 1\right)\mathclose{}
> && \text{(heights of $L$ and $R$)}
> \\&= 2 \cdot 2^{{h\mathopen{}\left(T\right)\mathclose{}}} - 1
> && \text{(adding like terms)}
> \\&= 2^{{h\mathopen{}\left(T\right)\mathclose{}} + 1} - 1.
> && \text{(adding exponents)}
> \end{aligned}
> \tag{10}$$
>
> By structural induction, the inequality holds for every binary tree.

> **NOTE:**
>
> **Example 9 (Using the bound)**  
>
> - The [binary tree](#def-binary-tree) $B$ of [Example 2](#exm-binary-tree) has size 9 and height 3, and $9 \le 2^{4} - 1 = 15$, as [Theorem 1](#thm-binary-size) says.
> - A binary tree with 1000 vertices has height at least 9: a binary tree of height at most 8 has at most $2^{9} - 1 = 511$ vertices.

> **NOTE:**
>
> **Example 10 (A binary tree with three full levels)** With $\operatorname{single}$ as in [Remark 2](#rem-single), let
>
> $$\begin{aligned}S_1 &= {\operatorname{node}\mathopen{}\left(b, {\operatorname{single}\mathopen{}\left(a\right)\mathclose{}}, {\operatorname{single}\mathopen{}\left(c\right)\mathclose{}}\right)\mathclose{}},
> \\ S_2 &= {\operatorname{node}\mathopen{}\left(f, {\operatorname{single}\mathopen{}\left(e\right)\mathclose{}}, {\operatorname{single}\mathopen{}\left(g\right)\mathclose{}}\right)\mathclose{}},
> \\ S &= {\operatorname{node}\mathopen{}\left(d, S_1, S_2\right)\mathclose{}}.
> \end{aligned}
> \tag{11}$$
>
> The [binary tree](#def-binary-tree) $S$ has 1 [vertex](#def-binary-tree) on [level](../chapters/rooted-trees.llms.md#def-tree-level) 0, 2 on level 1, and 4 on level 2, so its [size](#def-binary-size) is $1 + 2 + 4 = 7$.

> **NOTE:**
>
> **Example 11 (A binary tree that reaches the bound)** The [binary tree](#def-binary-tree) $S$ of [Example 10](#exm-seven-vertices) has [size](#def-binary-size) 7 and [height](#def-binary-height) 2, and $7 = 2^{3} - 1$, so $S$ reaches the bound of [Theorem 1](#thm-binary-size).
>
> [![A binary tree with three full rows. Row 1 holds d. Row 2 holds b and f. Row 3 holds a and c, below b, and e and g, below f.](../images/trees-seven.svg)](../images/trees-seven.svg "Figure 6: A binary tree of height 2 with 7 vertices, the most that its height allows.")
>
> Figure 6: A [binary tree](#def-binary-tree) of [height](#def-binary-height) 2 with 7 vertices, the most that its height allows.

# Definitions on this page

- [Definition 1 (Ordered rooted tree)](#def-ordered-rooted-tree)
- [Definition 2 (Binary tree)](#def-binary-tree)
- [Definition 3 (Size of a binary tree)](#def-binary-size)
- [Definition 4 (Height of a binary tree)](#def-binary-height)

# References

\[1\]

Wikipedia contributors, “Tree (graph theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Tree_(graph_theory)>

\[2\]

Wiktionary contributors, “Binary tree — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/binary_tree>

\[3\]

Wikipedia contributors, “Binary tree — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Binary_tree>

\[4\]

Wiktionary contributors, “Size — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/size>

\[5\]

Wiktionary contributors, “Height — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/height>

Back to top
