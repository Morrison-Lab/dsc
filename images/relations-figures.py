"""Draw the figures of chapters/relations.qmd, chapters/equivalence-relations.qmd,
chapters/functions-as-relations.qmd, chapters/relation-composition.qmd
and chapters/inverse-functions.qmd.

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

# The relation "has the same length as" on K as a directed graph: plain
# (exm-same-length), and with its classes circled (exm-equivalence-classes).
NODE_RADIUS = 0.62
length_pos = {
    "if": (0, 0),
    "let": (2.0, 0),
    "list": (4.2, 0),
    "cond": (7.0, 0),
    "cons": (5.6, 2.2),
    "define": (9.4, 0),
}


def same_length_graph(name, classes):
    """Draw "has the same length as" on K, circling its classes if classes is true."""
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    for label, xy in length_pos.items():
        node(ax, xy, label, fontsize=10 if len(label) > 4 else 12)
        loop(ax, xy, 270 if label != "cons" else 90)
    for a, b in [("list", "cond"), ("cond", "cons"), ("cons", "list")]:
        arrow(ax, length_pos[a], length_pos[b], rad=0.18)
        arrow(ax, length_pos[b], length_pos[a], rad=0.18)
    if classes:
        for (x, y), (w, h) in [((0, -0.45), (1.8, 3.0)), ((2.0, -0.45), (1.8, 3.0)), ((5.6, 0.55), (4.8, 4.9)),
                               ((9.4, -0.45), (1.8, 3.0))]:
            ax.add_patch(Ellipse((x, y), w, h, fill=False, lw=1.2, ls="--", ec="#555555"))
    ax.set_xlim(-1.1, 10.5)
    ax.set_ylim(-2.1, 3.8)
    save_svg(fig, ax, name)


same_length_graph("relations-same-length-graph.svg", classes=False)
same_length_graph("relations-same-length.svg", classes=True)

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


# Arrow diagrams of chapters/functions-as-relations.qmd: inputs in a left
# column, outputs in a right column, an arrow from each input to each output it
# is related to. One data unit is one inch, so the boxes fit the words.
MARK = "#D55E00"  # Okabe-Ito vermilion, for the place where a property fails
MISSED = "#888888"
ROW_GAP = 0.34
ARROW_SPAN = 1.3


def column_half_width(items):
    return 0.06 * max(len(item) for item in items) + 0.16


def column(ax, x, items, title):
    """Draw the box of items, top to bottom at x, under an italic set name; return their positions."""
    half = column_half_width(items)
    bottom = -(len(items) - 1) * ROW_GAP
    ax.add_patch(
        FancyBboxPatch(
            (x - half, bottom - 0.2),
            2 * half,
            -bottom + 0.4,
            boxstyle="round,pad=0,rounding_size=0.12",
            fill=False,
            lw=1.1,
            ls="--",
            ec="#555555",
        )
    )
    ax.text(x, 0.36, title, ha="center", va="center", fontsize=13, style="italic")
    return {item: (x, -i * ROW_GAP) for i, item in enumerate(items)}


def arrow_diagram(name, inputs, outputs, pairs, names, marks=(), missed=()):
    """Draw the relation pairs from inputs to outputs and save it as name.

    marks: outputs, or inputs prefixed "<", drawn in MARK with their arrows, to
    show where a function fails to be one or fails to be injective;
    missed: outputs no arrow reaches, drawn in gray italics, so the cue does
    not rest on color alone.
    """
    left_half, right_half = column_half_width(inputs), column_half_width(outputs)
    right_x = left_half + ARROW_SPAN + right_half
    rows = max(len(inputs), len(outputs))
    fig, ax = plt.subplots(figsize=(right_x + left_half + right_half + 0.2, (rows - 1) * ROW_GAP + 0.8))
    left = column(ax, 0, inputs, names[0])
    right = column(ax, right_x, outputs, names[1])
    for item, (x, y) in left.items():
        color = MARK if "<" + item in marks else "black"
        ax.text(x, y, item, ha="center", va="center", fontsize=12, color=color,
                weight="bold" if color == MARK else "normal")
    for item, (x, y) in right.items():
        color = MARK if item in marks else MISSED if item in missed else "black"
        ax.text(x, y, item, ha="center", va="center", fontsize=12, color=color,
                weight="bold" if color == MARK else "normal",
                style="italic" if item in missed else "normal")
    for a, b in pairs:
        hit = b in marks or "<" + a in marks
        ax.add_patch(
            FancyArrowPatch(
                (left_half + 0.04, left[a][1]),
                (right_x - right_half - 0.04, right[b][1]),
                arrowstyle="-|>",
                mutation_scale=12,
                lw=1.8 if hit else 1.1,
                color=MARK if hit else "black",
                shrinkA=0,
                shrinkB=0,
            )
        )
    ax.set_xlim(-left_half - 0.1, right_x + right_half + 0.1)
    ax.set_ylim(-(rows - 1) * ROW_GAP - 0.25, 0.55)
    save_svg(fig, ax, name)


G_ITEMS = ["rock", "paper", "scissors"]
B_PAIRS = [("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")]
F_ITEMS = ["Ada", "Ben", "Cora", "Dev", "Eva"]
P_PAIRS = [("Ada", "Ben"), ("Ada", "Cora"), ("Ben", "Dev"), ("Cora", "Eva")]
K_LENGTHS = {"if": 2, "let": 3, "cond": 4, "list": 4, "cons": 4, "define": 6}
LEN_PAIRS = [(w, str(n)) for w, n in K_LENGTHS.items()]
LEN_OUTPUTS = [str(n) for n in range(7)] + ["..."]
NONNEG_INTS = r"$\mathbb{Z}_{\geq 0}$"

# The function b and the relation P (exm-function-or-not-figure); b again in
# exm-surjective-figure and exm-bijective-figure.
arrow_diagram("functions-b.svg", G_ITEMS, G_ITEMS, B_PAIRS, ("G", "G"))
arrow_diagram("functions-parent.svg", F_ITEMS, F_ITEMS, P_PAIRS, ("F", "F"),
              marks=("<Ada", "<Dev", "<Eva"))

# dup on four short strings, and len_K with its collision at 4 (exm-injective-figure).
arrow_diagram("functions-dup.svg", ["0", "1", "01", "10"], ["00", "11", "0101", "1010"],
              [("0", "00"), ("1", "11"), ("01", "0101"), ("10", "1010")], ("inputs", "outputs"))
arrow_diagram("functions-len-collision.svg", list(K_LENGTHS), LEN_OUTPUTS, LEN_PAIRS,
              ("K", NONNEG_INTS), marks=("4",))
# len_K with the outputs it misses (exm-surjective-figure).
arrow_diagram("functions-len-missed.svg", list(K_LENGTHS), LEN_OUTPUTS, LEN_PAIRS,
              ("K", NONNEG_INTS), missed=("0", "1", "5"))
# flip on the four strings of length 2 (exm-bijective-figure).
arrow_diagram("functions-flip.svg", ["00", "01", "10", "11"], ["00", "01", "10", "11"],
              [("00", "11"), ("01", "10"), ("10", "01"), ("11", "00")], ("inputs", "outputs"))

# The graph of len_K as six points (exm-graph-length-figure).
fig, ax = plt.subplots(figsize=(4.4, 2.6))
words = list(K_LENGTHS)
ax.plot(range(len(words)), list(K_LENGTHS.values()), "o", color="#0072B2", ms=7)
for i, w in enumerate(words):
    ax.annotate(f"({w}, {K_LENGTHS[w]})", (i, K_LENGTHS[w]), textcoords="offset points",
                xytext=(0, 8), ha="center", fontsize=8)
ax.set_xticks(range(len(words)), words)
ax.set_yticks(range(8))
ax.set_ylim(0, 7.5)
ax.set_xlim(-0.6, len(words) - 0.4)
ax.grid(axis="y", color="#dddddd", lw=0.6)
ax.set_xlabel("word $a$ of $K$ (first entry)")
ax.set_ylabel("length (second entry)")
plt.rcParams["svg.hashsalt"] = "functions-graph-length.svg"
graph_path = out_dir / "functions-graph-length.svg"
fig.savefig(graph_path, bbox_inches="tight", facecolor="white", metadata={"Date": None})
plt.close(fig)
graph_path.write_text(re.sub(r"[ \t]*<!--.*?-->\n?", "", graph_path.read_text(), flags=re.S))


# Figures of chapters/relation-composition.qmd and chapters/inverse-functions.qmd.
def reverse(pairs):
    return [(b, a) for a, b in pairs]


def chain_diagram(name, columns, steps, names, step_labels, marks=()):
    """Draw relations from each column to the next, left to right, and save it as name.

    columns: the items of each column; steps: the pairs from each column to the
    next; step_labels: the name of each step, written above its arrows;
    marks: (step, a, b) triples drawn in MARK and thicker, to trace paths.
    """
    halves = [column_half_width(items) for items in columns]
    xs = [0.0]
    for left_half, right_half in zip(halves, halves[1:]):
        xs.append(xs[-1] + left_half + ARROW_SPAN + right_half)
    rows = max(len(items) for items in columns)
    width = xs[-1] + halves[0] + halves[-1] + 0.2
    fig, ax = plt.subplots(figsize=(width, (rows - 1) * ROW_GAP + 0.8))
    places = [column(ax, x, items, title) for x, items, title in zip(xs, columns, names)]
    for spots in places:
        for item, (x, y) in spots.items():
            ax.text(x, y, item, ha="center", va="center", fontsize=12)
    for i, pairs in enumerate(steps):
        start_x, end_x = xs[i] + halves[i] + 0.04, xs[i + 1] - halves[i + 1] - 0.04
        ax.text((start_x + end_x) / 2, 0.36, step_labels[i], ha="center", va="center", fontsize=12)
        for a, b in pairs:
            hit = (i, a, b) in marks
            ax.add_patch(
                FancyArrowPatch(
                    (start_x, places[i][a][1]),
                    (end_x, places[i + 1][b][1]),
                    arrowstyle="-|>",
                    mutation_scale=12,
                    lw=1.8 if hit else 1.1,
                    color=MARK if hit else "black",
                    shrinkA=0,
                    shrinkB=0,
                )
            )
    ax.set_xlim(-halves[0] - 0.1, xs[-1] + halves[-1] + 0.1)
    ax.set_ylim(-(rows - 1) * ROW_GAP - 0.25, 0.55)
    save_svg(fig, ax, name)


# P and its inverse "is a child of" (exm-inverse-relation-figure).
arrow_diagram("relations-parent.svg", F_ITEMS, F_ITEMS, P_PAIRS, ("F", "F"))
arrow_diagram("relations-parent-inverse.svg", F_ITEMS, F_ITEMS, reverse(P_PAIRS), ("F", "F"))

# P followed by P, with the paths from Ada traced, and the composite P o P
# (exm-relation-composition-figure).
chain_diagram(
    "relations-parent-chain.svg",
    [F_ITEMS, F_ITEMS, F_ITEMS],
    [P_PAIRS, P_PAIRS],
    ("F", "F", "F"),
    ("$P$", "$P$"),
    marks={(0, "Ada", "Ben"), (0, "Ada", "Cora"), (1, "Ben", "Dev"), (1, "Cora", "Eva")},
)
arrow_diagram("relations-grandparent.svg", F_ITEMS, F_ITEMS, [("Ada", "Dev"), ("Ada", "Eva")], ("F", "F"))

# The directed graph of B with the arrows of B^2 dashed (exm-beats-square-figure).
fig, ax = plt.subplots(figsize=(4, 4.0))
NODE_RADIUS = 0.75
game = {"rock": (0, 0), "paper": (3.6, 0), "scissors": (1.8, 2.9)}
for label, xy in game.items():
    node(ax, xy, label)
for a, b in B_PAIRS:
    arrow(ax, game[a], game[b], rad=0.12)
for a, b in reverse(B_PAIRS):
    ax.add_patch(
        FancyArrowPatch(
            game[a],
            game[b],
            connectionstyle="arc3,rad=0.12",
            shrinkA=NODE_RADIUS * 72 / 2.0,
            shrinkB=NODE_RADIUS * 72 / 2.0,
            zorder=1,
            arrowstyle="-|>",
            mutation_scale=16,
            lw=1.8,
            color=MARK,
            linestyle=(0, (4, 2.5)),
        )
    )
ax.text(1.8, -1.25, "solid: $B$      dashed: $B^2$", ha="center", va="center", fontsize=12)
ax.set_xlim(-1.0, 4.6)
ax.set_ylim(-1.6, 3.8)
save_svg(fig, ax, "relations-beats-square.svg")

# flip followed by flip on the strings of length 2 (exm-flip-twice-figure).
TWO_BITS = ["00", "01", "10", "11"]
FLIP_PAIRS = [("00", "11"), ("01", "10"), ("10", "01"), ("11", "00")]
chain_diagram("functions-flip-twice.svg", [TWO_BITS, TWO_BITS, TWO_BITS], [FLIP_PAIRS, FLIP_PAIRS],
              ("inputs", "", "outputs"), ("flip", "flip"))

# b and its inverse function (exm-inverse-function-figure).
arrow_diagram("functions-b-inverse.svg", G_ITEMS, G_ITEMS, reverse(B_PAIRS), ("G", "G"))

# flip o pad and pad o flip on 0 and 1 (exm-function-composition-figure).
chain_diagram("functions-flip-after-pad.svg", [["0", "1"], ["00", "10"], ["11", "01"]],
              [[("0", "00"), ("1", "10")], [("00", "11"), ("10", "01")]],
              ("inputs", "", "outputs"), ("pad", "flip"))
chain_diagram("functions-pad-after-flip.svg", [["0", "1"], ["1", "0"], ["10", "00"]],
              [[("0", "1"), ("1", "0")], [("1", "10"), ("0", "00")]],
              ("inputs", "", "outputs"), ("flip", "pad"))

# Hasse diagram of "divides" on the divisors of 12 (exm-divisors-twelve-hasse).
fig, ax = plt.subplots(figsize=(3.2, 4.0))
NODE_RADIUS = 0.42
DIVISORS = {"1": (1.0, 0), "2": (0, 1.5), "3": (2.0, 1.5), "4": (0, 3.0), "6": (2.0, 3.0), "12": (1.0, 4.5)}
COVERS = [("1", "2"), ("1", "3"), ("2", "4"), ("2", "6"), ("3", "6"), ("4", "12"), ("6", "12")]
for a, b in COVERS:
    ax.plot(*zip(DIVISORS[a], DIVISORS[b]), color="black", lw=1.4, zorder=1)
for label, xy in DIVISORS.items():
    node(ax, xy, label)
ax.set_xlim(-0.7, 2.7)
ax.set_ylim(-0.7, 5.2)
save_svg(fig, ax, "relations-divisors-twelve.svg")
