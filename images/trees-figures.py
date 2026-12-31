"""Draw the trees of the pages in the Trees chapter.

Usage: python3 images/trees-figures.py images/
"""
# check-one-function-per-file: allow-multiple
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "dsc-trees"
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

out_dir = Path(sys.argv[1])

NODE_RADIUS = 0.36
LINE = dict(lw=1.6, color="black")
TIMES = "\u00d7"
MINUS = "\u2212"


def node(ax, xy, label, radius=None):
    r = radius or NODE_RADIUS
    ax.add_patch(Circle(xy, r, fill=True, fc="white", ec="black", lw=1.4, zorder=2))
    ax.text(xy[0], xy[1], label, ha="center", va="center", fontsize=13, zorder=3)


def edge(ax, start, end, radius=None, style="solid"):
    r = radius or NODE_RADIUS
    if style == "solid":
        kw = dict(LINE)
    elif style == "thick":
        kw = dict(lw=3.4, color="black")
    else:
        kw = dict(lw=1.2, color="#888888", linestyle=(0, (4, 3)))
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-",
            shrinkA=r * 72 / 2.0,
            shrinkB=r * 72 / 2.0,
            zorder=1,
            **kw,
        )
    )


def finish(fig, ax, name, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    # An SVG with no date and fixed ids comes out the same on every run.
    extra = {"metadata": {"Date": None}} if name.endswith(".svg") else {}
    fig.savefig(out_dir / name, bbox_inches="tight", facecolor="white", **extra)
    plt.close(fig)


def draw(ax, pos, edges, labels=True):
    for label, xy in pos.items():
        node(ax, xy, label if labels else "")
    for u, v in edges:
        edge(ax, pos[u], pos[v])


# The pipes between seven houses (exr-pipes).
PIPES = {"p": (0, 1.2), "r": (0, -0.4), "q": (1.3, 0.4), "s": (2.8, 0.4), "t": (4.3, 0.4), "u": (5.6, 1.2), "w": (5.6, -0.4)}
fig, ax = plt.subplots(figsize=(4.6, 1.9), dpi=200)
draw(ax, PIPES, [("p", "q"), ("q", "r"), ("q", "s"), ("s", "t"), ("t", "u"), ("t", "w")])
finish(fig, ax, "trees-pipes.png", (-0.6, 6.2), (-1.0, 1.8))

# Three graphs: a tree T, a graph H with a cycle, and a forest F (exm-trees-or-not).
fig, ax = plt.subplots(figsize=(7.4, 2.3), dpi=200)
T = {"a": (0, 1.4), "b": (0.8, 0.5), "c": (0, -0.4), "d": (1.9, 0.5), "e": (2.7, -0.4)}
draw(ax, T, [("a", "b"), ("b", "c"), ("b", "d"), ("d", "e")])
H = {k: (x + 4.0, y) for k, (x, y) in {"a": (0, 1.4), "b": (0.8, 0.5), "c": (0.8, -0.6), "d": (1.9, 0.0), "e": (2.7, 1.0)}.items()}
draw(ax, H, [("a", "b"), ("b", "c"), ("c", "d"), ("d", "b"), ("d", "e")])
F = {k: (x + 8.0, y) for k, (x, y) in {
    "a": (0, 1.2), "b": (0, -0.2), "c": (1.1, 1.2), "d": (1.1, -0.2),
    "e": (2.9, 0.5), "f": (2.2, 1.4), "g": (3.8, 1.2), "h": (2.9, -0.6)}.items()}
draw(ax, F, [("c", "d"), ("e", "f"), ("e", "g"), ("e", "h")])
for x, name in [(1.35, "T"), (5.35, "H"), (9.9, "F")]:
    ax.text(x, -1.45, name, ha="center", fontsize=13, style="italic")
finish(fig, ax, "trees-or-not.png", (-0.6, 12.4), (-1.8, 1.9))

# The phone tree of the club, rooted at a (exr-phone-calls), and rooted at c (exm-rerooted).
PHONE = {"a": (0, 0), "b": (-2.0, -1.3), "c": (0, -1.3), "d": (2.0, -1.3),
         "e": (-2.8, -2.6), "f": (-1.2, -2.6), "g": (2.0, -2.6), "h": (2.0, -3.9)}
PHONE_EDGES = [("a", "b"), ("a", "c"), ("a", "d"), ("b", "e"), ("b", "f"), ("d", "g"), ("g", "h")]
for name, pos, height in [
    ("trees-phone.png", PHONE, 3),
    ("trees-phone-c.png",
     {"c": (0, 0), "a": (0, -1.3), "b": (-1.3, -2.6), "d": (1.3, -2.6),
      "e": (-2.1, -3.9), "f": (-0.5, -3.9), "g": (1.3, -3.9), "h": (1.3, -5.2)}, 4),
]:
    fig, ax = plt.subplots(figsize=(4.0, 1.0 + 0.9 * height), dpi=200)
    draw(ax, pos, PHONE_EDGES)
    for k in range(height + 1):
        ax.text(3.6, -1.3 * k, f"level {k}", ha="left", va="center", fontsize=10)
    finish(fig, ax, name, (-3.4, 5.0), (-1.3 * height - 0.6, 0.6))


# The phone tree with a box around the subtree of each child of the root (exm-root-and-subtrees).
fig, ax = plt.subplots(figsize=(4.6, 3.6), dpi=200)
SUBTREES = {"a": (0, 0), "b": (-2.2, -1.5), "c": (0, -1.5), "d": (2.2, -1.5),
            "e": (-3.0, -2.8), "f": (-1.4, -2.8), "g": (2.2, -2.8), "h": (2.2, -4.1)}
draw(ax, SUBTREES, PHONE_EDGES)
for left, bottom, width, height in [(-3.6, -3.4, 2.8, 2.5), (-0.55, -2.1, 1.1, 1.2), (1.6, -4.7, 1.2, 3.8)]:
    ax.add_patch(Rectangle((left, bottom), width, height, fill=False, ec="#0072B2", lw=1.6, ls=(0, (5, 3)), zorder=0))
finish(fig, ax, "trees-root-subtrees.svg", (-3.8, 3.0), (-4.9, 0.6))


def binary_positions(tree, x, y, dx, dy=1.2, out=None):
    """tree = (label, left, right); returns {key: (x, y)} and the edges, keyed by path."""
    if out is None:
        out = ({}, [])
    pos, edges = out
    key = f"{len(pos)}"
    pos[key] = (tree[0], (x, y))
    for child, sign in [(tree[1], -1), (tree[2], 1)]:
        if child is not None:
            ckey = f"{len(pos)}"
            binary_positions(child, x + sign * dx, y - dy, dx / 2, dy, out)
            edges.append((key, ckey))
    return out


def draw_binary(ax, tree, x, y, dx, dy=1.2, radius=None):
    pos, edges = binary_positions(tree, x, y, dx, dy)
    for key, (label, xy) in pos.items():
        node(ax, xy, label, radius)
    for u, v in edges:
        edge(ax, pos[u][1], pos[v][1], radius)


# The five binary trees with three vertices (sol-three-vertices).
fig, ax = plt.subplots(figsize=(7.0, 2.0), dpi=200)
leaf = ("", None, None)
SHAPES = [
    ("", ("", leaf, None), None),
    ("", ("", None, leaf), None),
    ("", leaf, leaf),
    ("", None, ("", leaf, None)),
    ("", None, ("", None, leaf)),
]
for i, shape in enumerate(SHAPES):
    draw_binary(ax, shape, 2.6 * i, 0, 0.7, dy=0.9, radius=0.2)
finish(fig, ax, "trees-three-vertices.png", (-1.5, 11.8), (-2.1, 0.4))

# The binary tree B (exm-binary-tree).
B = ("m", ("f", ("c", None, None), ("h", None, ("j", None, None))),
          ("t", ("r", ("p", None, None), None), ("w", None, None)))
fig, ax = plt.subplots(figsize=(4.4, 2.9), dpi=200)
draw_binary(ax, B, 0, 0, 2.2)
finish(fig, ax, "trees-binary.png", (-3.8, 3.8), (-4.2, 0.5))

# A left child and a right child (exm-left-right).
fig, ax = plt.subplots(figsize=(3.4, 1.6), dpi=200)
draw_binary(ax, ("x", ("y", None, None), None), 0, 0, 0.9)
draw_binary(ax, ("x", None, ("y", None, None)), 3.4, 0, 0.9)
finish(fig, ax, "trees-left-right.png", (-1.4, 4.8), (-1.7, 0.5))

# The expression tree of (7 - 2) x (3 + 4 x 2) (exm-expression-tree).
EXPR = (TIMES, (MINUS, ("7", None, None), ("2", None, None)),
               ("+", ("3", None, None), (TIMES, ("4", None, None), ("2", None, None))))
fig, ax = plt.subplots(figsize=(4.2, 2.9), dpi=200)
draw_binary(ax, EXPR, 0, 0, 2.4)
finish(fig, ax, "trees-expression.png", (-4.1, 4.7), (-4.2, 0.5))

# The town graph W: towns a to f around g (exr-fewest-roads), with spanning trees drawn thick.
HUB = {"a": (0, 2), "b": (1.73, 1), "c": (1.73, -1), "d": (0, -2), "e": (-1.73, -1), "f": (-1.73, 1), "g": (0, 0)}
HUB_EDGES = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f"), ("f", "a"), ("g", "a"), ("g", "c"), ("g", "e")]
for name, tree in [
    ("trees-hub.png", None),
    ("trees-hub-spanning.png", [("a", "b"), ("b", "c"), ("c", "g"), ("g", "e"), ("e", "d"), ("e", "f")]),
    ("trees-hub-bfs.png", [("a", "b"), ("a", "f"), ("a", "g"), ("b", "c"), ("f", "e"), ("c", "d")]),
    ("trees-hub-dfs.png", [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f"), ("e", "g")]),
]:
    fig, ax = plt.subplots(figsize=(2.9, 3.1), dpi=200)
    for label, xy in HUB.items():
        node(ax, xy, label)
    chosen = None if tree is None else {frozenset(e) for e in tree}
    for u, v in HUB_EDGES:
        if chosen is None:
            style = "solid"
        else:
            style = "thick" if frozenset((u, v)) in chosen else "dashed"
        edge(ax, HUB[u], HUB[v], style=style)
    finish(fig, ax, name, (-2.3, 2.3), (-2.6, 2.6))


# The four traversal orders of B, each drawn as B with every vertex numbered by its
# position in the order (exm-preorder, exm-inorder, exm-postorder), and the level
# order drawn with the levels of B shaded (exm-level-order).
def traversal(tree, order):
    """List the labels of a binary tree (label, left, right) in preorder, inorder or postorder."""
    if tree is None:
        return []
    label, left, right = tree
    parts = {
        "preorder": [label] + traversal(left, order) + traversal(right, order),
        "inorder": traversal(left, order) + [label] + traversal(right, order),
        "postorder": traversal(left, order) + traversal(right, order) + [label],
    }
    return parts[order]


def level_order(tree):
    """List the labels of a binary tree level by level, left to right, as breadth-first search does."""
    queue, labels = [tree], []
    while queue:
        label, left, right = queue.pop(0)
        labels.append(label)
        queue += [child for child in (left, right) if child is not None]
    return labels


def positions(labels):
    """Map each label to its place in the list, counting from 1."""
    return {label: place for place, label in enumerate(labels, start=1)}


TRAVERSAL_DY = 1.2
TRAVERSAL_POS, TRAVERSAL_EDGES = binary_positions(B, 0, 0, 2.4, TRAVERSAL_DY)
# Where each number sits beside its vertex: away from the edges at that vertex.
BADGE_OFFSET = {
    "m": (0.52, 0.36), "f": (-0.52, 0.36), "t": (0.52, 0.36), "h": (0.52, 0.36), "r": (-0.52, 0.36),
    "c": (-0.68, 0), "w": (0.68, 0), "j": (-0.68, 0), "p": (0.68, 0),
}
BADGE_RADIUS = 0.21


def numbered_tree(name, numbers, shade_levels=False):
    """Draw B with a number beside each vertex; numbers maps each label to its number."""
    fig, ax = plt.subplots(figsize=(4.6, 3.3), dpi=200)
    if shade_levels:
        for k in range(4):
            fc = "#d9d9d9" if k % 2 == 0 else "#f2f2f2"
            ax.add_patch(Rectangle((-4.6, -TRAVERSAL_DY * k - 0.6), 11.6, 1.2, fc=fc, ec="none", zorder=0))
            ax.text(4.9, -TRAVERSAL_DY * k, f"level {k}", ha="left", va="center", fontsize=10)
    for u, v in TRAVERSAL_EDGES:
        edge(ax, TRAVERSAL_POS[u][1], TRAVERSAL_POS[v][1])
    for label, (x, y) in TRAVERSAL_POS.values():
        node(ax, (x, y), label)
        dx, dy = BADGE_OFFSET[label]
        ax.add_patch(Circle((x + dx, y + dy), BADGE_RADIUS, fc="black", ec="black", zorder=4))
        ax.text(x + dx, y + dy, str(numbers[label]), ha="center", va="center",
                fontsize=9, color="white", fontweight="bold", zorder=5)
    if shade_levels:
        finish(fig, ax, name, (-4.6, 7.0), (-4.25, 0.65))
    else:
        finish(fig, ax, name, (-4.6, 4.6), (-4.1, 0.75))


for order in ("preorder", "inorder", "postorder"):
    numbered_tree(f"trees-{order}.svg", positions(traversal(B, order)))
numbered_tree("trees-level-bands.svg", positions(level_order(B)), shade_levels=True)


# The size and the height of the binary tree rooted at each vertex of B
# (exm-binary-size-steps, exm-binary-height-steps).
def measures(tree):
    """Return the size and the height of a binary tree, and both for every vertex, keyed by label."""
    if tree is None:
        return 0, -1, {}
    label, left, right = tree
    left_size, left_height, left_all = measures(left)
    right_size, right_height, right_all = measures(right)
    size = 1 + left_size + right_size
    height = 1 + max(left_height, right_height)
    return size, height, {**left_all, **right_all, label: (size, height)}


MEASURES = measures(B)[2]
numbered_tree("trees-sizes.svg", {label: size for label, (size, _) in MEASURES.items()})
numbered_tree("trees-heights.svg", {label: height for label, (_, height) in MEASURES.items()})

# The binary tree of height 2 with seven vertices (exm-binary-size).
fig, ax = plt.subplots(figsize=(3.4, 2.2), dpi=200)
draw_binary(ax, ("d", ("b", ("a", None, None), ("c", None, None)), ("f", ("e", None, None), ("g", None, None))), 0, 0, 1.6)
finish(fig, ax, "trees-seven.svg", (-2.9, 2.9), (-2.9, 0.5))

# A path and a star with five vertices, the vertices of degree 1 shaded (exm-degree-one-two).
fig, ax = plt.subplots(figsize=(6.4, 1.8), dpi=200)
SHADED = "#9ecae1"
PATH = {k: (1.2 * i, 0) for i, k in enumerate("abcde")}
STAR = {"c": (7.6, 0), "a": (6.4, 0.9), "b": (8.8, 0.9), "d": (6.4, -0.9), "e": (8.8, -0.9)}
draw(ax, PATH, list(zip("abcd", "bcde")), labels=False)
draw(ax, STAR, [("c", k) for k in "abde"], labels=False)
for xy in [PATH["a"], PATH["e"], *(STAR[k] for k in "abde")]:
    ax.add_patch(Circle(xy, NODE_RADIUS, fill=True, fc=SHADED, ec="black", lw=1.4, zorder=3))
finish(fig, ax, "trees-path-star.svg", (-0.6, 9.4), (-1.4, 1.4))

# A knockout tournament of 9 players in three-player games, a full 3-ary tree (exm-full-m-ary-tree).
fig, ax = plt.subplots(figsize=(6.4, 2.6), dpi=200)
R = 0.2
FINAL = (4.9, 0)
GAMES = [(1.3 * (3 * g + 1) - 0.3, -1.3) for g in range(3)]
PLAYERS = [(1.3 * p - 0.3, -2.6) for p in range(9)]
for g, gxy in enumerate(GAMES):
    edge(ax, FINAL, gxy, radius=R)
    for p in range(3 * g, 3 * g + 3):
        edge(ax, gxy, PLAYERS[p], radius=R)
for xy in [FINAL, *GAMES, *PLAYERS]:
    ax.add_patch(Circle(xy, R, fill=True, fc="white", ec="black", lw=1.4, zorder=2))
for xy in [FINAL, *GAMES]:
    ax.add_patch(Circle(xy, R, fill=True, fc="black", ec="black", lw=1.4, zorder=3))
ax.text(10.9, 0, "final", va="center", fontsize=10)
ax.text(10.9, -1.3, "round 1", va="center", fontsize=10)
ax.text(10.9, -2.6, "players", va="center", fontsize=10)
finish(fig, ax, "trees-full-3-ary.svg", (-0.7, 12.2), (-3.0, 0.4))


# The phone tree with some of its vertices shaded: the ancestors of h, the descendants
# of d, the leaves, and the internal vertices (exm-ancestor, exm-descendant,
# exm-tree-leaf, exm-internal-vertex). Each set is computed from the edges, which
# PHONE_EDGES lists as (parent, child).
PHONE_PARENT = {child: parent for parent, child in PHONE_EDGES}


def ancestors(vertex):
    """List the ancestors of a vertex of the phone tree, from its parent up to the root."""
    above = []
    while vertex in PHONE_PARENT:
        vertex = PHONE_PARENT[vertex]
        above.append(vertex)
    return above


def shaded_phone_tree(name, shaded, ringed=None):
    """Draw the phone tree with the vertices in shaded filled, and a second ring around ringed."""
    fig, ax = plt.subplots(figsize=(3.4, 3.2), dpi=200)
    draw(ax, PHONE, PHONE_EDGES)
    for label in shaded:
        ax.add_patch(Circle(PHONE[label], NODE_RADIUS, fc=SHADED, ec="black", lw=1.4, zorder=2.5))
    if ringed is not None:
        ax.add_patch(Circle(PHONE[ringed], NODE_RADIUS + 0.12, fc="white", ec="black", lw=1.4, zorder=1.5))
    finish(fig, ax, name, (-3.3, 2.6), (-4.5, 0.5))


INTERNAL = [v for v in PHONE if v in PHONE_PARENT.values()]
shaded_phone_tree("trees-phone-ancestors.svg", ancestors("h"), ringed="h")
shaded_phone_tree("trees-phone-descendants.svg", [v for v in PHONE if "d" in ancestors(v)], ringed="d")
shaded_phone_tree("trees-phone-leaves.svg", [v for v in PHONE if v not in INTERNAL])
shaded_phone_tree("trees-phone-internal.svg", INTERNAL)
