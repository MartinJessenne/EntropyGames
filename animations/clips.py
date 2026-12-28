"""Les six clips de la soutenance. Chaque nombre affiché est calculé, jamais recopié.

Aperçu d'un clip : uv run python render.py Mots --quick
"""

from itertools import product

import numpy as np
from common import (
    DESPOTE, FAINT, GRAPH, INK, MUTED, PEUPLE, TRIBUN, TROUBLE, Clip, math, stacked, text,
)
from manim import (
    DOWN, LEFT, PI, RIGHT, UP, ArcBetweenPoints, Arrow, Circle, Create, CurvedArrow, DashedLine,
    Dot, FadeIn, FadeOut, GrowFromEdge, Indicate, LaggedStart, Line, MoveAlongPath, Rectangle,
    ReplacementTransform, RoundedRectangle, ValueTracker, VGroup, VMobject, always_redraw,
    linear, smooth,
)

GOLDEN = (1 + 5**0.5) / 2


def french(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


class Mots(Clip):
    """L'arbre des mots, puis la règle qui coupe des branches, puis le facteur par lettre."""

    DEPTH = 4
    X0, DX, SPAN = -5.9, 2.35, 4.7

    def place(self, word):
        """Milieu des feuilles que porte le nœud, A au-dessus de B."""
        width = self.SPAN / 2 ** len(word)
        first = int("0" + word.replace("A", "0").replace("B", "1"), 2)
        return np.array([self.X0 + self.DX * len(word), 0.65 + self.SPAN / 2 - width * (first + 0.5), 0])

    def construct(self):
        words = [["".join(w) for w in product("AB", repeat=k)] for k in range(self.DEPTH + 1)]
        nodes, edges = {}, {}
        for level in words:
            for word in level:
                radius = 0.15 if len(word) == self.DEPTH else 0.2
                if not word:
                    nodes[word] = Dot(self.place(word), radius=0.09, color=INK)
                    continue
                disc = Circle(radius, color=INK, stroke_width=2.5, fill_opacity=1,
                              fill_color=INK if word[-1] == "A" else "#000000").move_to(self.place(word))
                letter = text(word[-1], 15 if len(word) == self.DEPTH else 20,
                              "#000000" if word[-1] == "A" else INK, 600).move_to(disc)
                nodes[word] = VGroup(disc, letter)
                edges[word] = Line(self.place(word[:-1]), self.place(word), color=MUTED, stroke_width=2.5).set_z_index(-1)

        def column(k):
            return self.X0 + self.DX * k

        def counts(values):
            return [math(str(v), 44).move_to([column(k + 1), -2.45, 0]) for k, v in enumerate(values)]

        legend = text("nombre de mots", 24, MUTED).move_to([column(0) + 0.1, -2.45, 0])
        free = counts([2**k for k in range(1, self.DEPTH + 1)])
        self.play(FadeIn(nodes[""]), FadeIn(legend), run_time=0.5)
        for k in range(1, self.DEPTH + 1):
            self.play(
                LaggedStart(*[Create(edges[w]) for w in words[k]], lag_ratio=0.04),
                LaggedStart(*[FadeIn(nodes[w], scale=0.5) for w in words[k]], lag_ratio=0.04),
                FadeIn(free[k - 1], shift=0.2 * UP), run_time=0.8,
            )
        times = [math("times 2", 28, MUTED).move_to([column(k) + self.DX / 2, -3.0, 0]) for k in range(1, self.DEPTH)]
        self.play(LaggedStart(*[FadeIn(t) for t in times], lag_ratio=0.2), run_time=0.7)
        self.step()

        self.play(FadeOut(VGroup(*times)), run_time=0.3)
        allowed = [[w for w in level if "BB" not in w] for level in words]
        kept = counts([len(level) for level in allowed[1:]])
        for k in range(2, self.DEPTH + 1):
            cut = [w for w in words[k] if "BB" in w]
            self.play(
                *[nodes[w].animate.set_opacity(0.13) for w in cut],
                *[edges[w].animate.set_stroke(opacity=0.13) for w in cut],
                ReplacementTransform(free[k - 1], kept[k - 1]), run_time=0.9,
            )
        self.step()

        sizes = [len(level) for level in allowed]
        ratios = [
            math(f'times "{french(sizes[k + 1] / sizes[k])}"', 28, MUTED).move_to(times[k - 1])
            for k in range(1, self.DEPTH)
        ]
        self.play(LaggedStart(*[FadeIn(r) for r in ratios], lag_ratio=0.2), run_time=0.8)
        limit = stacked(math(f'phi approx "{french(GOLDEN, 3)}"', 56),
                        text("fois plus de mots", 26, MUTED), text("à chaque lettre", 26, MUTED)).move_to([5.35, 0.65, 0])
        self.play(FadeIn(limit, shift=0.3 * RIGHT), run_time=0.8)
        self.step()


class Jetons(Clip):
    """Le jeton se dédouble chez Peuple : compter les jetons, c'est compter les trajets."""

    X = {"d": -5.2, "t": -1.75, "p": 1.7, "e": 5.15}
    Y = {
        "d1": 2.05, "d2": 0.35, "d3": -1.35, "t1": 2.35, "t2": 0.9, "t3": -0.55, "t4": -2.0,
        "p1": 2.35, "p2": 0.9, "p3": -0.55, "p4": -2.0, "e1": 2.05, "e2": 0.35, "e3": -1.35,
    }
    ROLE = {"d": DESPOTE, "t": TRIBUN, "p": PEUPLE, "e": DESPOTE}

    def at(self, name):
        return np.array([self.X[name[0]], self.Y[name], 0])

    def token(self, count, where):
        disc = Circle(0.33, color=INK, fill_color=INK, fill_opacity=1, stroke_width=0)
        return VGroup(disc, math(str(count), 34, "#000000")).move_to(self.at(where)).set_z_index(5)

    def construct(self):
        # L'arrivée d'un tour est dessinée à part, sous le nom e, pour se lire de gauche à droite.
        arcs = [a if a[0] != "p" else a[:2] + "e" + a[3] for a in GRAPH["arcs"]]
        best = {t: next(a[2:] for a in GRAPH["best"] if a[:2] == t) for t in ("d1", "d2", "d3", "t1", "t2", "t4")}
        shapes = {}
        for name in self.Y:
            color = self.ROLE[name[0]]
            shape = RoundedRectangle(corner_radius=0.08, width=0.62, height=0.62) if name[0] == "p" else Circle(0.33)
            shape.set_stroke(color, 3).set_fill("#000000", 1).move_to(self.at(name))
            shapes[name] = VGroup(shape, math(f"{'d' if name[0] == 'e' else name[0]}_{name[1]}", 30, color).move_to(shape))
        self.lines = {
            a: Arrow(self.at(a[:2]), self.at(a[2:]), buff=0.38, stroke_width=3, color=FAINT,
                     max_tip_length_to_length_ratio=0.06, tip_length=0.18).set_z_index(-1)
            for a in arcs
        }
        heads = VGroup(*[
            text(label, 26, color, 600).move_to([(self.X[a] + self.X[b]) / 2, 3.05, 0])
            for label, a, b, color in (("Despote choisit", "d", "t", DESPOTE), ("Tribun choisit", "t", "p", TRIBUN),
                                       ("Peuple est libre", "p", "e", PEUPLE))
        ])
        self.play(LaggedStart(*[FadeIn(s) for s in shapes.values()], lag_ratio=0.04), FadeIn(heads), run_time=1)
        self.play(LaggedStart(*[Create(line) for line in self.lines.values()], lag_ratio=0.03), run_time=1)
        here = {"2": self.token(1, "d2")}
        amounts = {"2": 1}
        self.score = self.total(1, 0)
        self.play(FadeIn(here["2"], scale=0.4), FadeIn(self.score), run_time=0.6)
        self.step()

        for turn, pace in ((1, 1.0), (2, 0.85)):
            here, amounts = self.turn(here, amounts, best, turn, pace)
            self.step()
        for turn in (3, 4):
            here, amounts = self.turn(here, amounts, best, turn, 0.5)
        self.step()

        prisoner = self.token(1, "d1")
        fresh = self.total(1, 0)
        self.play(*[FadeOut(t) for t in here.values()], FadeIn(prisoner, scale=0.4), *self.dim(),
                  ReplacementTransform(self.score, fresh), run_time=0.7)
        self.score = fresh
        here, amounts = {"1": prisoner}, {"1": 1}
        for turn in (1, 2, 3):
            here, amounts = self.turn(here, amounts, best, turn, 0.5)
        self.step()

    def total(self, value, turns):
        unit = "trajet" if value == 1 else "trajets"
        label = text(f"{turns} tour{'s' if turns > 1 else ''} :", 28, MUTED)
        return VGroup(label, math(str(value), 52), text(unit, 28, MUTED)).arrange(RIGHT, buff=0.22).move_to([0, -2.95, 0])

    def dim(self):
        return [line.animate.set_color(FAINT).set_stroke(width=3) for line in self.lines.values()]

    def turn(self, here, amounts, best, number, pace):
        """Avance d'un tour : un choix de Despote, un choix de Tribun, puis tous ceux de Peuple.

        Les jetons restent à droite et les flèches prises en couleur, pour que l'arrêt montre le tour.
        """
        if number > 1:
            self.play(*[token.animate.move_to(self.at("d" + state)) for state, token in here.items()],
                      *self.dim(), run_time=0.8 * pace)
        for player, color in (("d", DESPOTE), ("t", TRIBUN)):
            moves, lit = [], []
            for state, token in here.items():
                source = state if len(state) == 2 else "d" + state
                arc = source + best[source]
                lit.append(self.lines[arc].animate.set_color(color).set_stroke(width=6))
                moves.append(token.animate.move_to(self.at(arc[2:])))
            self.play(*lit, run_time=0.45 * pace)
            self.play(*moves, run_time=0.75 * pace)
            here = {best[s if len(s) == 2 else "d" + s]: t for s, t in here.items()}
            amounts = {best[s if len(s) == 2 else "d" + s]: a for s, a in amounts.items()}
        arrivals, moves, lit = {}, [], []
        for p, token in here.items():
            exits = [a for a in self.lines if a[:2] == p]
            for arc in exits:
                clone = self.token(amounts[p], p)
                self.add(clone)
                lit.append(self.lines[arc].animate.set_color(PEUPLE).set_stroke(width=6))
                moves.append((clone, arc[2:]))
                arrivals[arc[3]] = arrivals.get(arc[3], 0) + amounts[p]
            self.remove(token)
        self.play(*lit, run_time=0.45 * pace)
        self.play(*[clone.animate.move_to(self.at(goal)) for clone, goal in moves], run_time=0.8 * pace)
        merged = {state: self.token(value, "e" + state) for state, value in sorted(arrivals.items())}
        score = self.total(sum(arrivals.values()), number)
        self.play(*[FadeOut(clone) for clone, _ in moves], *[FadeIn(t) for t in merged.values()],
                  ReplacementTransform(self.score, score), run_time=0.35 * pace)
        self.score = score
        self.wait(0.35 * pace)
        return merged, arrivals


class Marcheur(Clip):
    """Un ticket par mot : la bonne loi donne à chaque lettre sa part des mots qui restent."""

    LETTERS = 5
    LEFT, WIDTH, TOP, ROW = -6.1, 10.4, 2.35, 0.86

    def construct(self):
        words = ["".join(w) for w in product("AB", repeat=self.LETTERS) if "BB" not in "".join(w)]
        n, unit = len(words), self.WIDTH / len(words)

        def block(prefix):
            """La brique d'un début de mot, large comme le nombre de mots qui commencent ainsi."""
            inside = [i for i, w in enumerate(words) if w.startswith(prefix)]
            width = unit * len(inside)
            left = self.LEFT + unit * inside[0]
            y = self.TOP - self.ROW * (len(prefix) - 0.5)
            is_a = prefix[-1] == "A"
            shape = Rectangle(width=width - 0.05, height=self.ROW - 0.08, stroke_color=INK, stroke_width=2,
                              fill_color=INK if is_a else "#000000", fill_opacity=1 if is_a else 0)
            shape.move_to([left + width / 2, y, 0])
            return VGroup(shape, text(prefix[-1], 26, "#000000" if is_a else INK, 600).move_to(shape)), len(inside)

        rows = [sorted({w[:k] for w in words}) for k in range(1, self.LETTERS + 1)]
        blocks = {p: block(p) for row in rows for p in row}
        floor = self.TOP - self.ROW * self.LETTERS
        tickets = VGroup(*[
            VGroup(*[text(c, 19, MUTED) for c in w]).arrange(DOWN, buff=0.05).move_to([self.LEFT + unit * (i + 0.5), 0.3, 0])
            for i, w in enumerate(words)
        ])
        frames = VGroup(*[
            RoundedRectangle(corner_radius=0.06, width=unit - 0.12, height=1.75, stroke_color=PEUPLE, stroke_width=2.5).move_to(t)
            for t in tickets
        ])
        uniform = stacked(math(f"{n}", 60, PEUPLE), text("mots permis", 26), text("un ticket chacun", 24, MUTED)).move_to([5.75, 0.3, 0])
        self.play(LaggedStart(*[FadeIn(VGroup(f, t), shift=0.2 * UP) for f, t in zip(frames, tickets)], lag_ratio=0.06),
                  FadeIn(uniform), run_time=1.6)
        self.step()

        first = [blocks[p][0] for p in rows[0]]
        shares = [blocks[p][1] for p in rows[0]]
        self.play(FadeOut(frames), FadeOut(uniform),
                  *[ReplacementTransform(VGroup(*[tickets[i] for i, w in enumerate(words) if w[0] == p]), blocks[p][0])
                    for p in rows[0]], run_time=1.1)
        head = [math(f"{s} / {n}", 36, PEUPLE).next_to(b, UP, buff=0.14) for s, b in zip(shares, first)]
        label = text("1re lettre", 22, MUTED).move_to([5.75, first[0].get_y(), 0])
        self.play(*[FadeIn(h, shift=0.15 * DOWN) for h in head], FadeIn(label), run_time=0.7)
        self.step()

        for k, row in enumerate(rows[1:], start=2):
            tag = text(f"{k}e lettre", 22, MUTED).move_to([5.75, self.TOP - self.ROW * (k - 0.5), 0])
            self.play(LaggedStart(*[GrowFromEdge(blocks[p][0], UP) for p in row], lag_ratio=0.05), FadeIn(tag), run_time=0.7)
        rng, landed = np.random.default_rng(4), np.zeros(n, dtype=int)
        order = np.concatenate([rng.permutation(n), rng.permutation(n)])
        self.drops = VGroup()
        for start, stop, pace in ((0, 1, 1.5), (1, 2, 1.0), (2, 13, 1.3), (13, 26, 1.3)):
            falls = []
            for i in order[start:stop]:
                x = self.LEFT + unit * (i + 0.5)
                dot = Dot([x, self.TOP + 0.25, 0], radius=0.09, color=PEUPLE).set_z_index(6)
                goal = [x, floor - 0.2 - 0.22 * landed[i], 0]
                landed[i] += 1
                falls.append(dot.animate(rate_func=linear).move_to(goal))
                self.drops.add(dot)
            self.play(LaggedStart(*falls, lag_ratio=0.12), run_time=pace)
        self.step()

        limits = [math(e, 36, PEUPLE).move_to(h) for e, h in zip(('1 slash phi approx "0,62"', '1 slash phi^2 approx "0,38"'), head)]
        self.play(*[ReplacementTransform(h, l) for h, l in zip(head, limits)], run_time=0.9)
        self.step()


class Oscillation(Clip):
    """Zoomer vers 0 : sin(ln λ) se reproduit à l'identique, une courbe sage finit par se poser."""

    LEFT, WIDTH, HEIGHT, BASE = -5.6, 11.2, 1.75, 0.15

    def curve(self, function, log_window, color):
        # Échantillonnage serré près de 0, où les oscillations s'accumulent.
        s = np.concatenate([np.geomspace(1e-7, 0.02, 700), np.linspace(0.02, 1, 900)[1:]])
        points = np.zeros((len(s), 3))
        points[:, 0] = self.LEFT + self.WIDTH * s
        points[:, 1] = self.BASE + self.HEIGHT * function(s, log_window)
        return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(points)

    @staticmethod
    def wild(s, log_window):
        return np.sin(np.log(s) + log_window)

    @staticmethod
    def tame(s, log_window):
        t = 1 - 2 * s * np.exp(log_window)
        return 0.6 * (16 * t**5 - 20 * t**3 + 5 * t)

    def construct(self):
        x_axis = Arrow([self.LEFT - 0.1, -2.15, 0], [self.LEFT + self.WIDTH + 0.6, -2.15, 0], color=MUTED, buff=0,
                       stroke_width=2.5, tip_length=0.18)
        y_axis = Line([self.LEFT, -2.15, 0], [self.LEFT, 2.35, 0], color=MUTED, stroke_width=2.5)
        names = VGroup(math("lambda", 34, MUTED).next_to(x_axis, RIGHT, buff=0.15),
                       math("0", 28, MUTED).next_to([self.LEFT, -2.15, 0], DOWN, buff=0.15))
        title = text("gain par tour", 24, MUTED).next_to(y_axis, UP, buff=0.12)

        def edge(power):
            label = "1" if power == 0 else f"10^(-{power})"
            return math(label, 28, MUTED).move_to([self.LEFT + self.WIDTH, -2.5, 0])

        log_window = ValueTracker(0)
        shape = self.curve(self.wild, 0, TROUBLE)
        name = math("sin(ln lambda)", 36, TROUBLE).move_to([4.6, 2.6, 0])
        right = edge(0)
        self.play(Create(x_axis), Create(y_axis), FadeIn(names), FadeIn(title), FadeIn(right), run_time=0.8)
        self.play(Create(shape), FadeIn(name), run_time=1.8)
        self.step()

        self.remove(shape)
        live = always_redraw(lambda: self.curve(self.wild, log_window.get_value(), TROUBLE))
        self.add(live)
        # sin(ln λ) est inchangée quand λ est divisé par e^(2π), environ 535.
        for zoom in (1, 2):
            fresh = edge("2,7" if zoom == 1 else "5,5")
            self.play(log_window.animate.set_value(-2 * PI * zoom), ReplacementTransform(right, fresh),
                      run_time=3.2, rate_func=smooth)
            right = fresh
            self.wait(0.3)
        self.step()

        log_window.set_value(-4 * PI)
        live.clear_updaters()
        calm = self.curve(self.tame, 0, INK)
        start = edge(0)
        calm_name = text("une courbe sage", 28, INK, 600).move_to(name)
        self.play(FadeOut(live), FadeOut(name), ReplacementTransform(right, start), run_time=0.5)
        self.play(Create(calm), FadeIn(calm_name), run_time=1.6)
        self.step()

        self.remove(calm)
        log_window.set_value(0)
        settled = always_redraw(lambda: self.curve(self.tame, log_window.get_value(), INK))
        self.add(settled)
        last = edge("4")
        self.play(log_window.animate.set_value(-4 * np.log(10)), ReplacementTransform(start, last), run_time=4, rate_func=smooth)
        level = self.BASE + self.HEIGHT * 0.6
        limit = DashedLine([self.LEFT, level + 0.28, 0], [self.LEFT + self.WIDTH, level + 0.28, 0], color=INK, stroke_width=2)
        limit.shift(0.28 * DOWN)
        self.play(FadeIn(limit), FadeIn(text("la limite", 26).move_to([3.9, level - 0.4, 0])), run_time=0.7)
        self.step()


class Amortissement(Clip):
    """L'échange de deux coordonnées : sauter par-dessus la solution, ou s'arrêter en chemin."""

    THETA = 0.25
    ORIGIN_, UNIT = np.array([-5.4, -2.45, 0]), 3.9

    def at(self, x):
        return self.ORIGIN_ + self.UNIT * np.array([x[0], x[1], 0])

    def bracket(self, k, gap, color):
        """Encadrement de μ au pas k : f(x) - x vaut -écart et +écart, donc μ est entre les deux."""
        x, height = 0.85 + 0.72 * k, 1.75 * abs(gap)
        bar = Line([x, 0.2 - height, 0], [x, 0.2 + height, 0], color=color, stroke_width=7)
        ends = [Line([x - 0.14, y, 0], [x + 0.14, y, 0], color=color, stroke_width=5) for y in (0.2 - height, 0.2 + height)]
        return VGroup(bar, *ends)

    def construct(self):
        o = self.ORIGIN_
        axes = VGroup(
            Arrow(o + 0.15 * LEFT, o + 5.0 * RIGHT, buff=0, color=MUTED, stroke_width=2.5, tip_length=0.18),
            Arrow(o + 0.15 * DOWN, o + 5.0 * UP, buff=0, color=MUTED, stroke_width=2.5, tip_length=0.18),
        )
        names = VGroup(math("x_1", 32, MUTED).next_to(axes[0], RIGHT, buff=0.12), math("x_2", 32, MUTED).next_to(axes[1], UP, buff=0.1))
        diagonal = DashedLine(o, o + 4.5 * (RIGHT + UP), color=INK, stroke_width=3)
        solution = text("solutions", 24, INK, 600).move_to(o + np.array([4.75, 4.0, 0]) + 0.35 * RIGHT)
        zero = DashedLine([0.4, 0.2, 0], [6.8, 0.2, 0], color=INK, stroke_width=2.5)
        side = VGroup(text("encadrement du gain", 24, MUTED).move_to([3.6, 2.75, 0]),
                      text("itération", 24, MUTED).move_to([3.6, -2.35, 0]), math("mu", 34, INK).move_to([7.0, 0.2, 0]))
        x = np.array([0.0, 1.0])
        point = Dot(self.at(x), radius=0.15, color=INK).set_z_index(5)
        self.play(FadeIn(axes), FadeIn(names), Create(diagonal), FadeIn(solution), FadeIn(zero), FadeIn(side), run_time=1)
        first = self.bracket(0, x[0] - x[1], TROUBLE)
        self.play(FadeIn(point, scale=0.4), FadeIn(first), run_time=0.6)
        self.step()

        trail, bars = VGroup(), VGroup(first)
        for k in range(1, 8):
            y = x[::-1]
            path = Line(self.at(x), self.at(y), color=TROUBLE, stroke_width=3, stroke_opacity=0.6)
            bar = self.bracket(k, y[0] - y[1], TROUBLE)
            trail.add(path)
            bars.add(bar)
            self.play(point.animate.move_to(self.at(y)), Create(path), run_time=0.75 if k < 3 else 0.4)
            self.play(FadeIn(bar), run_time=0.15)
            x = y
        self.step()

        x = np.array([0.0, 1.0])
        self.play(FadeOut(trail), bars.animate.set_opacity(0.18), point.animate.move_to(self.at(x)), run_time=0.7)
        for k in range(8):
            bar = self.bracket(k, x[0] - x[1], INK)
            y = self.THETA * x + (1 - self.THETA) * x[::-1]
            if k == 0:
                self.play(FadeIn(bar), run_time=0.3)
                ghost = Dot(self.at(x[::-1]), radius=0.15, color=TROUBLE, fill_opacity=0.45)
                self.play(FadeIn(ghost), run_time=0.4)
            else:
                self.play(FadeIn(bar), run_time=0.15)
            path = Line(self.at(x), self.at(y), color=INK, stroke_width=3, stroke_opacity=0.6)
            self.play(point.animate.move_to(self.at(y)), Create(path), run_time=0.8 if k < 3 else 0.4)
            x = y
        self.play(FadeOut(ghost), run_time=0.3)
        self.step()


class Promeneurs(Clip):
    """Deux promeneurs qui se croisent sans fin, puis se rejoignent dès que l'un peut attendre."""

    A, B = np.array([-3.4, 0.2, 0]), np.array([3.4, 0.2, 0])

    def other(self, place):
        return self.B if place is self.A else self.A

    def construct(self):
        places = VGroup(*[Circle(0.95, color=MUTED, stroke_width=3).move_to(p) for p in (self.A, self.B)])
        ways = VGroup(*[
            CurvedArrow(p + np.array([0.85 * side, 0.85 * side, 0]), q + np.array([-0.85 * side, 0.85 * side, 0]),
                        angle=-PI / 4, color=FAINT, stroke_width=4)
            for p, q, side in ((self.A, self.B, 1), (self.B, self.A, -1))
        ])
        full = Circle(0.3, color=INK, fill_color=INK, fill_opacity=1).move_to(self.A).set_z_index(5)
        ring = Circle(0.3, color=INK, fill_color="#000000", fill_opacity=1, stroke_width=7).move_to(self.B).set_z_index(5)
        spot = {full: self.A, ring: self.B}
        self.play(FadeIn(places), FadeIn(ways), FadeIn(full, scale=0.4), FadeIn(ring, scale=0.4), run_time=0.9)

        def cross(walker, tempo, shift=0.0):
            goal = self.other(spot[walker])
            spot[walker] = goal
            path = ArcBetweenPoints(walker.get_center(), goal + shift * RIGHT, angle=-PI / 3)
            return MoveAlongPath(walker, path, run_time=tempo)

        for tempo in (1.1, 0.8, 0.6, 0.6):
            self.play(cross(full, tempo), cross(ring, tempo))
            self.wait(0.12)
        never = text("ils se croisent sans fin", 32, TROUBLE, 600).move_to([0, -2.6, 0])
        self.play(FadeIn(never), run_time=0.4)
        self.step()

        loops = VGroup(*[
            CurvedArrow(p + np.array([-0.5, 0.95, 0]), p + np.array([0.5, 0.95, 0]), angle=-PI * 1.35, color=INK, stroke_width=4)
            for p in (self.A, self.B)
        ])
        chance = VGroup(*[math("theta", 36).next_to(loop, UP, buff=0.12) for loop in loops])
        self.play(FadeOut(never), Create(loops), FadeIn(chance), run_time=0.9)
        self.play(cross(full, 0.8), cross(ring, 0.8))
        self.wait(0.2)
        # L'anneau attend un tour, le disque avance : ils arrivent au même endroit.
        self.play(Indicate(loops[1 if spot[ring] is self.B else 0], color=INK, scale_factor=1.15), run_time=0.6)
        self.play(cross(full, 1.1, -0.36), ring.animate.shift(0.36 * RIGHT))
        met = text("même place, donc même avenir", 32, INK, 600).move_to([0, -2.6, 0])
        self.play(FadeIn(met), run_time=0.4)
        for _ in range(2):
            self.play(cross(full, 0.9, -0.36), cross(ring, 0.9, 0.36))
        self.step()


CLIPS = [Mots, Jetons, Marcheur, Oscillation, Amortissement, Promeneurs]
