"""Draw the figures of chapters/relations.qmd and chapters/equivalence-relations.qmd.

Usage: python3 images/relations-figures.py images/
"""
# check-one-function-per-file: allow-multiple
import math
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch

out_dir = Path(sys.argv[1])

NODE_RADIUS = 0.42
ARROW = dict(arrowstyle="-|>", mutation_scale=16, lw=1.4, color="black")


def node(ax, xy, label, fontsize=13):
    ax.add_patch(Circle(xy, NODE_RADIUS, fill=True, fc="white", ec="black", lw=1.4, zorder=2))
    ax.text(xy[0], xy[1], label, ha="center", va="center", fontsize=fontsize, zorder=3)


def arrow(ax, start, end, rad=0.0):
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            connectionstyle=f"arc3,rad={rad}",
            shrinkA=NODE_RADIUS * 72 / 2.0,
            shrinkB=NODE_RADIUS * 72 / 2.0,
            zorder=1,
            **ARROW,
        )
    )


def loop(ax, xy, angle):
    """Draw an arrow from the node at xy back to itself, pointing away at angle (degrees)."""
    a = math.radians(angle)
    spread = math.radians(28)
    start = (xy[0] + NODE_RADIUS * math.cos(a - spread), xy[1] + NODE_RADIUS * math.sin(a - spread))
    end = (xy[0] + NODE_RADIUS * math.cos(a + spread), xy[1] + NODE_RADIUS * math.sin(a + spread))
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            connectionstyle="arc3,rad=2.4",
            shrinkA=0,
            shrinkB=0,
            zorder=1,
            **ARROW,
        )
    )


def finish(fig, ax, name):
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(out_dir / name, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# Arrow diagram of the relation H from words to letters (exm-arrow-diagram).
fig, ax = plt.subplots(figsize=(5, 3.6), dpi=200)
words = {"cat": (0, 2.4), "dog": (0, 1.2), "owl": (0, 0)}
letters = {"c": (4, 2.7), "d": (4, 1.8), "o": (4, 0.9), "t": (4, 0)}
ax.add_patch(Ellipse((0, 1.2), 1.6, 4.0, fill=False, lw=1.2, ls="--"))
ax.add_patch(Ellipse((4, 1.35), 1.6, 4.3, fill=False, lw=1.2, ls="--"))
ax.text(0, 3.55, "W", ha="center", fontsize=14, style="italic")
ax.text(4, 3.85, "L", ha="center", fontsize=14, style="italic")
for label, xy in {**words, **letters}.items():
    node(ax, xy, label)
for w, x in [("cat", "c"), ("cat", "t"), ("dog", "d"), ("dog", "o"), ("owl", "o")]:
    arrow(ax, words[w], letters[x])
ax.set_xlim(-1.2, 5.2)
ax.set_ylim(-1.0, 4.2)
finish(fig, ax, "relations-word-letters.png")

# Directed graph of the relation "beats" (exm-relation-digraph).
fig, ax = plt.subplots(figsize=(4, 3.6), dpi=200)
NODE_RADIUS = 0.75
game = {"rock": (0, 0), "paper": (3.6, 0), "scissors": (1.8, 2.9)}
for label, xy in game.items():
    node(ax, xy, label)
for a, b in [("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")]:
    arrow(ax, game[a], game[b])
ax.set_xlim(-1.0, 4.6)
ax.set_ylim(-1.0, 3.8)
finish(fig, ax, "relations-beats.png")

# Directed graph of the relation "shares a letter with" (exm-shares-letter).
fig, ax = plt.subplots(figsize=(6, 2.6), dpi=200)
NODE_RADIUS = 0.45
animals = {"cat": (0, 0), "cow": (2.4, 0), "dog": (4.8, 0), "pig": (7.2, 0)}
for label, xy in animals.items():
    node(ax, xy, label)
    loop(ax, xy, 90)
for a, b in [("cat", "cow"), ("cow", "dog"), ("dog", "pig")]:
    arrow(ax, animals[a], animals[b], rad=-0.3)
    arrow(ax, animals[b], animals[a], rad=-0.3)
ax.set_xlim(-0.8, 8.0)
ax.set_ylim(-0.9, 1.6)
finish(fig, ax, "relations-shares-letter.png")

# The relation < on the reals as a set of points of the plane (exm-less-than-plane).
# A graph with axes, so it keeps its axes and is saved as a vector image.
fig, ax = plt.subplots(figsize=(4, 4))
lim = 3
ax.fill_between([-lim, lim], [-lim, lim], [lim, lim], color="#9ecae1", alpha=0.6, lw=0,
                label="points $(x, y)$ with $x < y$")
ax.plot([-lim, lim], [-lim, lim], ls="--", color="black", lw=1.2, label="line $y = x$ (not in the set)")
ax.plot([1], [2], "o", color="black")
ax.annotate("$(1, 2)$", (1, 2), textcoords="offset points", xytext=(-8, 6), ha="right")
ax.plot([2], [1], "o", mfc="white", color="black")
ax.annotate("$(2, 1)$", (2, 1), textcoords="offset points", xytext=(6, -12))
ax.set_xlim(-lim, lim)
ax.set_ylim(-lim, lim)
ax.set_aspect("equal")
ax.axhline(0, color="grey", lw=0.6)
ax.axvline(0, color="grey", lw=0.6)
ax.set_xlabel("$x$ (first entry of the pair)")
ax.set_ylabel("$y$ (second entry of the pair)")
ax.legend(loc="lower right", fontsize=8, framealpha=1)
plt.rcParams["svg.hashsalt"] = "relations-less-than"  # stable ids, so a rerun changes nothing
svg_path = out_dir / "relations-less-than.svg"
fig.savefig(svg_path, bbox_inches="tight", facecolor="white", metadata={"Date": None})
plt.close(fig)
# Matplotlib labels each glyph with a comment holding its text, such as the
# Unicode minus of a tick label; drop them so the file stays ASCII.
svg_path.write_text(re.sub(r"[ \t]*<!--.*?-->\n?", "", svg_path.read_text(), flags=re.S))


def save_svg(fig, ax, name):
    """Save a figure as an SVG that is ASCII and the same on every run."""
    ax.set_aspect("equal")
    ax.axis("off")
    plt.rcParams["svg.hashsalt"] = name
    path = out_dir / name
    fig.savefig(path, bbox_inches="tight", facecolor="white", metadata={"Date": None})
    plt.close(fig)
    path.write_text(re.sub(r"[ \t]*<!--.*?-->\n?", "", path.read_text(), flags=re.S))


# The six words of K in one row, in the order that keeps every block below contiguous.
K_WORDS = ["if", "let", "list", "cond", "cons", "define"]
GAP = 0.75


def half_width(word):
    return 0.12 * len(word) + 0.1


K_X = {}
K_RIGHT = 0.0
for _word in K_WORDS:
    K_X[_word] = K_RIGHT + half_width(_word)
    K_RIGHT = K_X[_word] + half_width(_word) + GAP
K_RIGHT -= GAP


# Okabe-Ito colors, distinct for color-blind readers, each block with its own line style.
BLOCK_STYLES = [
    ("#0072B2", "solid"),
    ("#D55E00", (0, (5, 2))),
    ("#009E73", (0, (1.5, 1.5))),
    ("#CC79A7", (0, (6, 2, 1.5, 2))),
]


def block(ax, words, style, height=0.42):
    """Outline the words of one block of a partition with a rounded box."""
    color, linestyle = BLOCK_STYLES[style]
    left = K_X[words[0]] - half_width(words[0]) - 0.15
    right = K_X[words[-1]] + half_width(words[-1]) + 0.15
    ax.add_patch(
        FancyBboxPatch(
            (left, -height),
            right - left,
            2 * height,
            boxstyle="round,pad=0,rounding_size=0.25",
            fill=False,
            ec=color,
            lw=2.2,
            ls=linestyle,
        )
    )


def words_row(ax):
    for word, x in K_X.items():
        ax.text(x, 0, word, ha="center", va="center", fontsize=14)


def partition_panel(name, blocks, heights=None, note=None):
    """Draw K in one row with the given blocks outlined, and save it as name."""
    fig, ax = plt.subplots(figsize=(6.4, 1.1))
    words_row(ax)
    for i, words in enumerate(blocks):
        block(ax, words, i, height=(heights or {}).get(i, 0.42))
    if note:
        word, text = note
        ax.text(K_X[word], -0.75, text, ha="center", va="center", fontsize=11, style="italic")
    ax.set_xlim(-0.4, K_RIGHT + 0.4)
    ax.set_ylim(-1.0, 0.75)
    save_svg(fig, ax, name)


# Partitions of K and collections that are not partitions (exm-set-partition).
FIRST_LETTER = [["if"], ["let", "list"], ["cond", "cons"], ["define"]]
partition_panel("relations-partition-first-letter.svg", FIRST_LETTER)
partition_panel(
    "relations-partition-overlap.svg",
    [["if", "let"], ["let", "list", "cond", "cons", "define"]],
    heights={0: 0.3, 1: 0.55},
)
partition_panel(
    "relations-partition-gap.svg",
    [["if"], ["let", "list"], ["cond", "cons"]],
    note=("define", "in no set"),
)
# The classes of "has the same length as", for comparison (exm-first-letter).
partition_panel("relations-partition-length.svg", [["if"], ["let"], ["list", "cond", "cons"], ["define"]])

# The relation "has the same length as" on K as a directed graph (exm-equivalence-classes).
fig, ax = plt.subplots(figsize=(6.4, 3.0))
NODE_RADIUS = 0.62
length_pos = {
    "if": (0, 0),
    "let": (2.0, 0),
    "list": (4.2, 0),
    "cond": (7.0, 0),
    "cons": (5.6, 2.2),
    "define": (9.4, 0),
}
for label, xy in length_pos.items():
    node(ax, xy, label, fontsize=10 if len(label) > 4 else 12)
    loop(ax, xy, 270 if label != "cons" else 90)
for a, b in [("list", "cond"), ("cond", "cons"), ("cons", "list")]:
    arrow(ax, length_pos[a], length_pos[b], rad=0.18)
    arrow(ax, length_pos[b], length_pos[a], rad=0.18)
for (x, y), (w, h) in [((0, -0.45), (1.8, 3.0)), ((2.0, -0.45), (1.8, 3.0)), ((5.6, 0.55), (4.8, 4.9)),
                       ((9.4, -0.45), (1.8, 3.0))]:
    ax.add_patch(Ellipse((x, y), w, h, fill=False, lw=1.2, ls="--", ec="#555555"))
ax.set_xlim(-1.1, 10.5)
ax.set_ylim(-2.1, 3.8)
save_svg(fig, ax, "relations-same-length.svg")

# The classes of congruence modulo 3 (exm-congruence-mod-three-classes): each
# integer from -6 to 8 sits in the row of its remainder, at its place on the number line.
fig, ax = plt.subplots(figsize=(6.4, 1.9))
MINUS = "\u2212"
for r in range(3):
    y = 2 - r
    color, _ = BLOCK_STYLES[r]
    ax.add_patch(
        FancyBboxPatch((-7.7, y - 0.33), 17.4, 0.66, boxstyle="round,pad=0,rounding_size=0.3",
                       fill=False, ec=color, lw=1.8)
    )
    ax.text(-8.6, y, f"$R_{r}$", ha="center", va="center", fontsize=14)
    ax.text(-7.1, y, "...", ha="center", va="center", fontsize=13)
    ax.text(9.1, y, "...", ha="center", va="center", fontsize=13)
for n in range(-6, 9):
    y = 2 - n % 3
    ax.text(n, y, str(n).replace("-", MINUS), ha="center", va="center", fontsize=13)
ax.set_xlim(-9.2, 10.0)
ax.set_ylim(-0.5, 2.5)
save_svg(fig, ax, "relations-mod-three.svg")
