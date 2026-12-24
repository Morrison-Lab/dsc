"""Draw the graphs of chapters/graphs.qmd and chapters/coloring-matchings.qmd.

Usage: python3 images/graphs-figures.py images/
"""
# check-one-function-per-file: allow-multiple
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "dsc-graphs"
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

out_dir = Path(sys.argv[1])

NODE_RADIUS = 0.36
LINE = dict(lw=1.6, color="black")


def node(ax, xy, label, radius=None):
    r = radius or NODE_RADIUS
    ax.add_patch(Circle(xy, r, fill=True, fc="white", ec="black", lw=1.4, zorder=2))
    size = 13 if len(label) < 6 else 11
    ax.text(xy[0], xy[1], label, ha="center", va="center", fontsize=size, zorder=3)


def edge(ax, start, end, rad=0.0, directed=False, radius=None):
    r = radius or NODE_RADIUS
    style = "-|>" if directed else "-"
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle=style,
            mutation_scale=16,
            connectionstyle=f"arc3,rad={rad}",
            shrinkA=r * 72 / 2.0,
            shrinkB=r * 72 / 2.0,
            zorder=1,
            **LINE,
        )
    )


def loop(ax, xy, angle, directed=False, radius=None):
    """Draw an edge from the vertex at xy back to itself, pointing away at angle (degrees)."""
    r = radius or NODE_RADIUS
    a = math.radians(angle)
    spread = math.radians(28)
    start = (xy[0] + r * math.cos(a - spread), xy[1] + r * math.sin(a - spread))
    end = (xy[0] + r * math.cos(a + spread), xy[1] + r * math.sin(a + spread))
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>" if directed else "-",
            mutation_scale=16,
            connectionstyle="arc3,rad=2.4",
            shrinkA=0,
            shrinkB=0,
            zorder=1,
            **LINE,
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


# The office graph G (exm-office-graph) and the graph H left after two cables are cut
# (exr-cut-cables).
OFFICE = {"a": (0, 1), "b": (1.6, 2), "c": (1.6, 0), "d": (3.2, 2), "e": (3.2, 0), "f": (4.8, 1)}
OFFICE_EDGES = [("a", "b"), ("a", "c"), ("b", "c"), ("b", "d"), ("c", "e"), ("d", "e"), ("d", "f"), ("e", "f")]
for name, edges in [
    ("graphs-office.png", OFFICE_EDGES),
    ("graphs-office-cut.png", [e for e in OFFICE_EDGES if e not in [("b", "d"), ("c", "e")]]),
]:
    fig, ax = plt.subplots(figsize=(4.4, 2.4), dpi=200)
    for label, xy in OFFICE.items():
        node(ax, xy, label)
    for u, v in edges:
        edge(ax, OFFICE[u], OFFICE[v])
    finish(fig, ax, name, (-0.6, 5.4), (-0.6, 2.6))

# The office graph drawn in columns by distance from a (exm-office-distance).
LEVELS = {"a": (0, 1), "b": (1.8, 2), "c": (1.8, 0), "d": (3.6, 2), "e": (3.6, 0), "f": (5.4, 1)}
fig, ax = plt.subplots(figsize=(4.8, 2.9), dpi=200)
for label, xy in LEVELS.items():
    node(ax, xy, label)
for u, v in OFFICE_EDGES:
    edge(ax, LEVELS[u], LEVELS[v])
for k, x in enumerate([0, 1.8, 3.6, 5.4]):
    ax.text(x, -0.85, f"distance {k}", ha="center", fontsize=10)
finish(fig, ax, "graphs-office-levels.png", (-0.8, 6.2), (-1.1, 2.6))

# A loop and two parallel edges (exm-loop-parallel).
fig, ax = plt.subplots(figsize=(4.6, 1.8), dpi=200)
SPOTS = {"p": (0, 0), "q": (1.8, 0), "r": (3.6, 0), "s": (5.4, 0)}
for label, xy in SPOTS.items():
    node(ax, xy, label)
loop(ax, SPOTS["p"], 90)
edge(ax, SPOTS["p"], SPOTS["q"])
edge(ax, SPOTS["q"], SPOTS["r"], rad=0.35)
edge(ax, SPOTS["q"], SPOTS["r"], rad=-0.35)
edge(ax, SPOTS["r"], SPOTS["s"])
finish(fig, ax, "graphs-loop-parallel.png", (-0.6, 6.0), (-0.8, 1.3))

# The bridges of Konigsberg as a graph (exm-konigsberg).
fig, ax = plt.subplots(figsize=(3.6, 3.6), dpi=200)
LAND = {"A": (0, 0), "B": (0, 2.2), "C": (0, -2.2), "D": (2.6, 0)}
for label, xy in LAND.items():
    node(ax, xy, label)
for rad in (0.3, -0.3):
    edge(ax, LAND["A"], LAND["B"], rad=rad)
    edge(ax, LAND["A"], LAND["C"], rad=rad)
edge(ax, LAND["A"], LAND["D"])
edge(ax, LAND["B"], LAND["D"])
edge(ax, LAND["C"], LAND["D"])
finish(fig, ax, "graphs-konigsberg.png", (-0.9, 3.3), (-2.8, 2.8))

# Links between four web pages (exm-web-links).
fig, ax = plt.subplots(figsize=(4.4, 3.4), dpi=200)
R = 0.72
PAGES = {"home": (0, 2.6), "about": (3.8, 2.6), "blog": (0, 0), "contact": (3.8, 0)}
for label, xy in PAGES.items():
    node(ax, xy, label, radius=R)
edge(ax, PAGES["home"], PAGES["about"], directed=True, radius=R)
edge(ax, PAGES["home"], PAGES["blog"], rad=0.25, directed=True, radius=R)
edge(ax, PAGES["blog"], PAGES["home"], rad=0.25, directed=True, radius=R)
loop(ax, PAGES["blog"], 225, directed=True, radius=R)
edge(ax, PAGES["blog"], PAGES["contact"], directed=True, radius=R)
edge(ax, PAGES["about"], PAGES["contact"], directed=True, radius=R)
edge(ax, PAGES["contact"], PAGES["home"], directed=True, radius=R)
finish(fig, ax, "graphs-web.png", (-1.6, 4.7), (-1.6, 3.5))

# Three triangles in a row (exm-triangles).
fig, ax = plt.subplots(figsize=(5.0, 2.2), dpi=200)
TRI = {"1": (0, 1.4), "2": (0, 0), "3": (1.3, 0.7), "4": (2.6, 1.4), "5": (3.9, 0.7), "6": (5.2, 1.4), "7": (5.2, 0)}
for label, xy in TRI.items():
    node(ax, xy, label)
for u, v in [("1", "2"), ("2", "3"), ("3", "1"), ("3", "4"), ("4", "5"), ("5", "3"), ("5", "6"), ("6", "7"), ("7", "5")]:
    edge(ax, TRI[u], TRI[v])
finish(fig, ax, "graphs-triangles.png", (-0.6, 5.8), (-0.6, 2.0))

# An envelope (exr-envelope).
fig, ax = plt.subplots(figsize=(2.8, 3.4), dpi=200)
ENV = {"v": (0, 0), "w": (2.4, 0), "x": (0, 2.4), "y": (2.4, 2.4), "z": (1.2, 3.8)}
for label, xy in ENV.items():
    node(ax, xy, label)
for u, v in [("v", "w"), ("v", "x"), ("w", "y"), ("x", "y"), ("v", "y"), ("w", "x"), ("x", "z"), ("y", "z")]:
    edge(ax, ENV[u], ENV[v])
finish(fig, ax, "graphs-envelope.png", (-0.6, 3.0), (-0.6, 4.4))

# The cube graph on the bit strings of length 3 (exm-cube-bipartite).
# Strings with an even number of 1s are shaded, to show the two parts.
fig, ax = plt.subplots(figsize=(3.8, 3.8), dpi=200)
R = 0.45
CUBE = {
    "000": (0, 0), "100": (3.6, 0), "010": (0, 3.6), "110": (3.6, 3.6),
    "001": (1.0, 1.0), "101": (2.6, 1.0), "011": (1.0, 2.6), "111": (2.6, 2.6),
}
for label, xy in CUBE.items():
    shade = "#d0d0d0" if label.count("1") % 2 == 0 else "white"
    ax.add_patch(Circle(xy, R, fill=True, fc=shade, ec="black", lw=1.4, zorder=2))
    ax.text(xy[0], xy[1], label, ha="center", va="center", fontsize=11, zorder=3)
for u in CUBE:
    for v in CUBE:
        if u < v and sum(x != y for x, y in zip(u, v)) == 1:
            edge(ax, CUBE[u], CUBE[v], radius=R)
finish(fig, ax, "graphs-cube.png", (-0.7, 4.3), (-0.7, 4.3))

# Fills for colors 1 to 4 of a coloring, light to dark, so they differ in grayscale too.
# Each vertex also shows its color's number, so the figure does not rely on color alone.
COLOR_FILLS = {1: "#ffffff", 2: "#fde68a", 3: "#7dd3fc", 4: "#1e3a8a"}


def colored_node(ax, xy, color, radius=None):
    r = radius or NODE_RADIUS
    ax.add_patch(Circle(xy, r, fill=True, fc=COLOR_FILLS[color], ec="black", lw=1.4, zorder=2))
    text_color = "white" if color == 4 else "black"
    ax.text(xy[0], xy[1], str(color), ha="center", va="center", fontsize=13, color=text_color, zorder=3)


# K4 and C5 with proper colorings (exm-chromatic-number).
fig, ax = plt.subplots(figsize=(5.2, 2.6), dpi=200)
K4 = {1: (0, 0), 2: (2, 0), 3: (2, 2), 4: (0, 2)}
for u in K4:
    for v in K4:
        if u < v:
            edge(ax, K4[u], K4[v])
for color, xy in K4.items():
    colored_node(ax, xy, color)
ax.text(1, -0.85, "$K_4$", ha="center", fontsize=12)
C5_COLORS = [1, 2, 1, 2, 3]
C5 = {}
for k in range(5):
    angle = math.radians(90 + 72 * k)
    C5[k] = (4.6 + 1.1 * math.cos(angle), 1.0 + 1.1 * math.sin(angle))
for k in range(5):
    edge(ax, C5[k], C5[(k + 1) % 5])
for k, xy in C5.items():
    colored_node(ax, xy, C5_COLORS[k])
    angle = math.radians(90 + 72 * k)
    ax.text(
        4.6 + 1.78 * math.cos(angle), 1.0 + 1.78 * math.sin(angle), f"$v_{k + 1}$",
        ha="center", va="center", fontsize=11,
    )
ax.text(4.6, -0.85, "$C_5$", ha="center", fontsize=12)
finish(fig, ax, "graphs-chromatic.svg", (-0.6, 6.6), (-1.2, 3.0))

# A bipartite graph drawn in two columns, one per color (thm-bipartite-coloring).
fig, ax = plt.subplots(figsize=(2.8, 3.0), dpi=200)
LEFT = {"a": (0, 2.4), "b": (0, 1.2), "c": (0, 0)}
RIGHT = {"w": (2.4, 2.4), "x": (2.4, 1.2), "y": (2.4, 0)}
for u, v in [("a", "w"), ("a", "x"), ("b", "w"), ("b", "y"), ("c", "x"), ("c", "y")]:
    edge(ax, LEFT[u], RIGHT[v])
for side, color in [(LEFT, 1), (RIGHT, 2)]:
    for label, xy in side.items():
        colored_node(ax, xy, color)
        dx = -0.62 if side is LEFT else 0.62
        ax.text(xy[0] + dx, xy[1], f"${label}$", ha="center", va="center", fontsize=12)
ax.text(0, -0.85, "$V_1$", ha="center", fontsize=12)
ax.text(2.4, -0.85, "$V_2$", ha="center", fontsize=12)
finish(fig, ax, "graphs-bipartite-columns.svg", (-1.0, 3.4), (-1.2, 2.9))

# The project-assignment graph: students on the left, projects on the right
# (exm-matching, exm-hall-condition, exm-hall-fails).
SHADE = "#d0d0d0"

# The office graph, its induced subgraph on b, c, d, and e, and a subgraph on the same
# vertices that leaves out one edge (exm-induced-subgraph).
KEPT = ["b", "c", "d", "e"]
KEPT_EDGES = [e for e in OFFICE_EDGES if e[0] in KEPT and e[1] in KEPT]
fig, ax = plt.subplots(figsize=(8.6, 2.6), dpi=200)
for dx, labels, edges in [
    (0, list(OFFICE), OFFICE_EDGES),
    (5.2, KEPT, KEPT_EDGES),
    (9.0, KEPT, [e for e in KEPT_EDGES if e != ("b", "c")]),
]:
    spots = {k: (OFFICE[k][0] + dx, OFFICE[k][1]) for k in labels}
    for label, xy in spots.items():
        fc = SHADE if label in KEPT else "white"
        ax.add_patch(Circle(xy, NODE_RADIUS, fill=True, fc=fc, ec="black", lw=1.4, zorder=2))
        ax.text(xy[0], xy[1], label, ha="center", va="center", fontsize=13, zorder=3)
    for u, v in edges:
        edge(ax, spots[u], spots[v])
finish(fig, ax, "graphs-induced.svg", (-0.6, 12.8), (-0.6, 2.6))

R = 0.42
STUDENTS = {"Ana": (0, 3.3), "Ben": (0, 2.2), "Cal": (0, 1.1), "Dee": (0, 0)}
PROJECTS = {"1": (3.0, 3.3), "2": (3.0, 2.2), "3": (3.0, 1.1), "4": (3.0, 0)}
LISTS = {"Ana": ["1", "2"], "Ben": ["1"], "Cal": ["2", "3"], "Dee": ["3", "4"]}


def project_graph(name, lists, matching=(), shaded=()):
    fig, ax = plt.subplots(figsize=(2.8, 3.2), dpi=200)
    for s, projects in lists.items():
        for p in projects:
            if (s, p) in matching:
                ax.plot(*zip(STUDENTS[s], PROJECTS[p]), color="black", lw=4.0, zorder=1)
            elif matching:
                # Edges outside the matching are thin and dashed, so the matching stands out.
                ax.plot(*zip(STUDENTS[s], PROJECTS[p]), color="black", lw=1.2, ls=(0, (4, 3)), zorder=1)
            else:
                ax.plot(*zip(STUDENTS[s], PROJECTS[p]), **LINE, zorder=1)
    for label, xy in {**STUDENTS, **PROJECTS}.items():
        fc = SHADE if label in shaded else "white"
        ax.add_patch(Circle(xy, R, fill=True, fc=fc, ec="black", lw=1.4, zorder=2))
        ax.text(xy[0], xy[1], label, ha="center", va="center", fontsize=11, zorder=3)
    finish(fig, ax, name, (-0.6, 3.6), (-0.6, 3.9))


project_graph(
    "graphs-project-matching.svg", LISTS,
    matching=[("Ana", "2"), ("Ben", "1"), ("Cal", "3"), ("Dee", "4")],
)
project_graph("graphs-project-hall.svg", LISTS, shaded=["Ana", "Ben", "Cal", "1", "2", "3"])
project_graph(
    "graphs-project-hall-fails.svg", {**LISTS, "Ana": ["1"]}, shaded=["Ana", "Ben", "1"],
)

# Three vertices of different degrees, with two parallel edges (exm-same-degree).
fig, ax = plt.subplots(figsize=(3.4, 1.2), dpi=200)
ROW = {"x": (0, 0), "y": (1.8, 0), "z": (3.6, 0)}
for label, xy in ROW.items():
    node(ax, xy, label)
for rad in (0.35, -0.35):
    edge(ax, ROW["x"], ROW["y"], rad=rad)
edge(ax, ROW["y"], ROW["z"])
finish(fig, ax, "graphs-three-degrees.svg", (-0.6, 4.2), (-0.7, 0.7))

# The two descriptions of one network: a pentagon and a five-pointed star (exm-same-network-figure).
fig, ax = plt.subplots(figsize=(5.6, 2.9), dpi=200)
CORNERS = [(1.4 * math.sin(2 * math.pi * k / 5), 1.4 * math.cos(2 * math.pi * k / 5)) for k in range(5)]
for shift, labels, steps in [(0, "12345", 1), (4.4, "pqrst", 2)]:
    spots = [(x + shift, y) for x, y in CORNERS]
    for label, xy in zip(labels, spots):
        node(ax, xy, label)
    for k in range(5):
        edge(ax, spots[k], spots[(k + steps) % 5])
finish(fig, ax, "graphs-same-network.svg", (-2, 6.4), (-1.8, 1.9))

# The complete bipartite graph K_{3,3} (exm-complete-bipartite-figure).
fig, ax = plt.subplots(figsize=(3.4, 2.4), dpi=200)
TOP = {"a": (0, 2), "b": (1.8, 2), "c": (3.6, 2)}
BOTTOM = {"x": (0, 0), "y": (1.8, 0), "z": (3.6, 0)}
for label, xy in {**TOP, **BOTTOM}.items():
    node(ax, xy, label)
for start in TOP.values():
    for end in BOTTOM.values():
        edge(ax, start, end)
finish(fig, ax, "graphs-k33.svg", (-0.6, 4.2), (-0.6, 2.6))

# The steps of a software project (exm-weakly-connected-figure).
fig, ax = plt.subplots(figsize=(5.6, 1.5), dpi=200)
STEPS = {"plan": (0, 0), "code": (2.2, 0), "test": (4.4, 0), "ship": (6.6, 0)}
R = 0.52
for label, xy in STEPS.items():
    node(ax, xy, label, radius=R)
edge(ax, STEPS["plan"], STEPS["code"], directed=True, radius=R)
edge(ax, STEPS["code"], STEPS["test"], rad=-0.3, directed=True, radius=R)
edge(ax, STEPS["test"], STEPS["code"], rad=-0.3, directed=True, radius=R)
edge(ax, STEPS["test"], STEPS["ship"], directed=True, radius=R)
finish(fig, ax, "graphs-project-steps.svg", (-0.7, 7.3), (-0.9, 0.9))

# The complete graphs K_1 to K_5, side by side (exm-complete-small).
fig, ax = plt.subplots(figsize=(7.2, 1.9), dpi=200)
R = 0.16
for n in range(1, 6):
    cx = 2.2 * (n - 1)
    if n == 1:
        spots = [(cx, 0)]
    else:
        spots = [(cx + 0.7 * math.sin(2 * math.pi * k / n), 0.7 * math.cos(2 * math.pi * k / n)) for k in range(n)]
    for xy in spots:
        node(ax, xy, "", radius=R)
    for i in range(n):
        for j in range(i + 1, n):
            edge(ax, spots[i], spots[j], radius=R)
    ax.text(cx, -1.15, f"$K_{n}$", ha="center", fontsize=12)
finish(fig, ax, "graphs-complete-small.svg", (-0.9, 9.7), (-1.4, 1.0))

# The office graph with computer b and its three cables left out (exm-subgraph).
fig, ax = plt.subplots(figsize=(4.4, 2.4), dpi=200)
for label, xy in OFFICE.items():
    if label != "b":
        node(ax, xy, label)
for u, v in OFFICE_EDGES:
    if "b" not in (u, v):
        edge(ax, OFFICE[u], OFFICE[v])
finish(fig, ax, "graphs-office-minus-b.svg", (-0.6, 5.4), (-0.6, 2.6))
